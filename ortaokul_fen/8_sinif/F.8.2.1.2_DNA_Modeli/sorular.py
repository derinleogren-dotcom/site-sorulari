KOD="F.8.2.1.2"; AD="DNA'nın yapısını model üzerinde gösterir."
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

# ---- bu kazanıma özgü çizimler
def _sarmal(ax,x0,y0,L=8,A=.9,tur=2,n=16,dizi=None,renkli=True,lw=3,numara=(),ayni=False):
    x=np.linspace(0,L,400); ph=2*np.pi*tur/L
    y1=A*np.sin(ph*x); y2=-A*np.sin(ph*x)
    dizi=dizi or ("ATGCGTACCAGTTGCA"*3)[:n]
    for k in range(n):
        xx=(k+.5)*L/n; a=A*np.sin(ph*xx); b=-a; m=(a+b)/2
        c1=BR[dizi[k]] if renkli else "#bdbdbd"; c2=(c1 if ayni else BR[ES[dizi[k]]]) if renkli else "#bdbdbd"
        ax.plot([x0+xx,x0+xx],[y0+a,y0+m],c=c1,lw=lw+1.5,solid_capstyle="butt",zorder=2)
        ax.plot([x0+xx,x0+xx],[y0+m,y0+b],c=c2,lw=lw+1.5,solid_capstyle="butt",zorder=2)
    # öndeki/arkadaki kenarlar
    ax.plot(x0+x,y0+y1,c="#5d4037",lw=lw,zorder=3); ax.plot(x0+x,y0+y2,c="#8d6e63",lw=lw,zorder=1)
    for et,xx,yy,lx,ly in numara:
        ax.plot([x0+xx,x0+lx],[y0+yy,y0+ly],c="#555",lw=.8,zorder=6); _no(ax,x0+lx,y0+ly,et)
def sarmal_ciz(gen=(5.6,2.2),**k):
    def f(ax):
        _sarmal(ax,0,0,**k); ax.set_xlim(-.4,k.get("L",8)+.4); ax.set_ylim(-1.6,1.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def cift_kart(liste,et=None,gen=(6,1.6),fs=11):
    """liste: [(üst dizi, alt dizi)] — her kart iki satır."""
    def f(ax):
        n=len(liste); w=2.5
        for i,(u,a) in enumerate(liste):
            x=i*(w+.35)
            ax.add_patch(mp.FancyBboxPatch((x,0),w,1.3,boxstyle="round,pad=.04",fc="#fffde7",ec="#8d6e63",lw=1.4))
            ax.text(x+w/2,.92,u,ha="center",va="center",fontsize=fs,family="DejaVu Sans Mono",weight="bold")
            ax.text(x+w/2,.65,"| "*len(u) if False else "",ha="center")
            ax.text(x+w/2,.38,a,ha="center",va="center",fontsize=fs,family="DejaVu Sans Mono",weight="bold")
            if et: (_no(ax,x+w/2,-.32,et[i]) if len(et[i])<3 else ax.text(x+w/2,-.32,et[i],ha="center",va="center",fontsize=10.5,weight="bold"))
        ax.set_xlim(-.1,n*(w+.35)-.25); ax.set_ylim(-.65,1.45); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)


# ===================== TEST =====================
# 1
CIZ["P01"]=dna("GATCCG",numara=[("1","f",2,"u"),("2","s",3,"u"),("3","b",4,"a")],cerceve=[(1,"a")],gen=(4.2,2.6))
q("kavram_iliskisi","görselli","kolay",
"Bir fen öğretmeni, akıllı tahtaya yansıttığı DNA modelinde bazı parçaları numaralandırıyor ve bir bölümü kesikli çerçeveyle gösteriyor.\n\n**Modeldeki 1, 2 ve 3 numaralı parçalar ile kesikli çerçeve içindeki yapı sırasıyla hangi seçenekte verilmiştir?**",
["Fosfat – Şeker – Organik baz – Nükleotid","Şeker – Fosfat – Organik baz – Gen","Fosfat – Organik baz – Şeker – Nükleotid","Fosfat – Şeker – Nükleotid – Gen"],
[None,"Yuvarlak parça fosfat, beşgen parça şekerdir; ayrıca çerçevedeki tek birim gen değil nükleotiddir.",
 "Beşgen biçimli 2 numaralı parça şekerdir; bazlar merdivenin basamaklarını oluşturan dikdörtgenlerdir.",
 "3 numara bir nükleotidin yalnız baz kısmını gösterir; çerçevedeki tek birim de gen değil nükleotiddir."],
"Modelde merdivenin kenarlarında yuvarlak fosfatlar (1) ve beşgen şekerler (2) art arda dizilir; basamakları ise üzerinde harf bulunan organik bazlar (3) oluşturur. Kesikli çerçeve bir fosfat, bir şeker ve bir bazı içine alır; bu birim nükleotiddir. Gen ise çok sayıda nükleotidden oluşan bir bölümdür, tek bir birim değildir.","P01")
# 2
GEM["P02"]=("""Two panels side by side, clean educational illustration on a plain light background. Panel 1: a long rope ladder hanging perfectly straight and flat, two brown ropes as the side rails and about twelve evenly spaced wooden rungs. Panel 2: the very same rope ladder, but now twisted evenly around its own long axis so that it forms a regular right-handed spiral, like a twisted ribbon or spiral staircase; the rungs stay horizontal and evenly spaced while the two ropes wind around each other. No people, no text, no numbers.""",["1. durum","2. durum"])
q("model_benzetme","görselli","kolay",
"Rehber öğretmen Nail Bey, DNA'nın yapısını bir halat merdivenle anlatıyor. Önce merdiveni düz olarak gösteriyor, sonra aynı merdiveni iki ucundan tutup bir yöne çeviriyor.\n\n**Merdivenin 2. durumu, DNA'nın hangi yapısal özelliğini en iyi temsil eder?**",
["İki zincirin birbiri etrafında dönerek sarmal oluşturmasını","Nükleotidlerin dört çeşit olmasını","DNA'nın paketlenerek kromozom oluşturmasını","Zincirlerin birbirinden ayrılarak eşlenmesini"],
[None,"Merdivende basamak çeşidi değişmemiştir; 2. durumda yalnızca merdivenin biçimi değişir.",
 "Merdiven makaraya sarılıp kısalmamıştır; kendi ekseni etrafında dönerek sarmal biçim almıştır.",
 "2. durumda halatlar birbirinden ayrılmaz, aksine birbiri etrafında dolanır."],
"1. durumdaki düz merdivende iki halat DNA'nın iki zincirini, basamaklar baz çiftlerini temsil eder. 2. durumda aynı merdiven ekseni etrafında çevrilmiş ve iki halat birbirinin etrafında dolanarak sarmal bir biçim almıştır. Bu, DNA'nın ikili sarmal yapısının modelidir. C seçeneği sarmal yapı ile kromozom oluşumunu karıştırır; paketlenme çok daha sıkı bir sarılmadır.","P02")
# 3
def _bos3(ax):
    _lad(ax,0,0,"ATGCAG",alt=["T","A"," ","G"," ","C"])
    for i,et in ((2,"K"),(4,"L")):
        x=i; yy=-1.15; _fosfat(ax,x-.45,yy,.12); _seker(ax,x,yy,.2); ax.plot([x-.45,x],[yy,yy],c=ESKI,lw=2.8,zorder=2)
        ax.add_patch(mp.Rectangle((x-.19,yy+.2),.38,.91,fc="white",ec="#333",ls="--",lw=1.2,zorder=3)); ax.text(x,yy+.65,et,ha="center",va="center",fontsize=11,weight="bold",color="#c62828")
    ax.plot([-.45,5.55],[-1.15,-1.15],c=ESKI,lw=2.8,zorder=1)
    ax.set_xlim(-.8,5.8); ax.set_ylim(-1.6,1.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P03"]=(_bos3,(4.2,2.2))
q("kural_uygulama","görselli","kolay",
"Ela, kartondan kestiği parçalarla bir DNA modeli yapıyor. Alt zincirdeki iki bazı henüz yapıştırmadığı için o yerleri K ve L harfleriyle işaretliyor.\n\n**Ela'nın K ve L yerlerine yapıştırması gereken bazlar sırasıyla hangileridir?**",
["Sitozin – Timin","Guanin – Adenin","Sitozin – Adenin","Guanin – Timin"],
[None,"K ve L'nin karşısındaki bazlar G ve A'dır; aynı bazı karşısına koymak eşleşme kuralına aykırıdır.",
 "K'nin karşısında G olduğu için K sitozindir; ancak L'nin karşısındaki A ile timin eşleşir, adenin değil.",
 "L doğru, K yanlıştır; guaninin karşısına guanin değil sitozin gelir."],
"DNA'da adenin yalnız timinle, guanin yalnız sitozinle eşleşir. Modelde K'nin üst zincirdeki karşılığı G (guanin) olduğu için K sitozin, L'nin karşılığı A (adenin) olduğu için L timin olmalıdır. B seçeneği, eşleşen bazların aynı olması gerektiğini sanan öğrencinin seçimidir.","P03")
# 4
CIZ["P04"]=dna("TGCAATGC",alt=list("ACGTTACC"),numara=[("1","b",1,"a"),("2","b",3,"a"),("3","b",5,"a"),("4","b",7,"a")],gen=(4.8,2.5))
q("hata_bulma","görselli","orta",
"Bir öğrenci grubu, proje ödevi için hazırladığı DNA modelini sınıfa getiriyor. Öğretmenleri, modelin alt zincirindeki numaralı bazlardan birinin yanlış yerleştirildiğini söylüyor.\n\n**Gruptaki öğrencilerin hangi numaralı bazı değiştirmesi gerekir?**",
["4","1","2","3"],
[None,"1 numaralı baz C'dir ve karşısındaki G ile doğru eşleşmiştir.",
 "2 numaralı baz T'dir ve karşısındaki A ile doğru eşleşmiştir.",
 "3 numaralı baz A'dır ve karşısındaki T ile doğru eşleşmiştir."],
"Modeldeki her basamakta A'nın T ile, G'nin C ile eşleşmesi gerekir. Numaralı bazlar sırayla incelendiğinde 1 (G–C), 2 (A–T) ve 3 (T–A) doğru eşleşmiştir. 4 numaralı konumda üst zincirde C, alt zincirde de C vardır; sitozin sitozinle eşleşmez. Bu baz guaninle değiştirilmelidir.","P04")
# 5
q("kural_uygulama","bağlam","orta",
"Bir belediye, parka cam plakalardan çift zincirli bir DNA heykeli yaptırıyor. Her cam plaka bir bazı gösteriyor ve plakalar DNA'daki eşleşme kuralına göre karşılıklı takılıyor. Heykelde toplam 40 plaka var; bunların 12'si adenini gösteren kırmızı plaka.\n\n**Heykelde sitozini gösteren kaç plaka vardır?**",
["8","12","16","28"],
[None,"Dört bazdan her birinin aynı sayıda olduğunu sanır; adeninle eşit olan sitozin değil timindir.",
 "40 − 24 = 16 bulur ama bu sayının guanin ile sitozinin toplamı olduğunu unutur; ikiye bölmez.",
 "Yalnız adenini çıkarır: 40 − 12 = 28 der; timin ve guanin plakalarını hesaba katmaz."],
"Adenin yalnız timinle eşleştiği için 12 adeninin karşısında 12 timin vardır; ikisi birlikte 24 plakadır. Geriye 40 − 24 = 16 plaka kalır. Bunlar karşılıklı eşleşen guanin ve sitozindir ve sayıları eşittir. 16 : 2 = 8 olduğundan heykelde 8 sitozin plakası vardır.",sira=True,dogru="8",kurgu="KG6")
# 6
GEM["P06"]=("""One panel, top view of a classroom table: a student-made DNA model lying completely flat on the table like a straight ladder. Two long red licorice sticks form the two straight parallel side rails. Between them, ten wooden toothpicks form the rungs; on each toothpick there are exactly two gummy candies touching in the middle. Gummy colours: red always paired with green, yellow always paired with white, in varying order along the ladder. Along each licorice rail, small marshmallows are stuck at each rung position. The whole model is straight and flat, NOT twisted. No people, no text, no numbers.""",[])
q("model_benzetme","görselli","orta",
"Mina, şekerlemelerle bir DNA modeli yapıyor. Meyankökü çubukları şeker-fosfat kenarlarını, kürdanlara takılı renkli jelibonlar bazları temsil ediyor.\n\n**Mina'nın modelinin DNA'yı daha doğru göstermesi için yapması gereken değişiklik hangisidir?**",
["İki kenarı birbirinin etrafında çevirerek modele sarmal biçim vermek","Her kürdana tek bir jelibon takmak","Jelibonların hepsini aynı renkte seçmek","Kenarlardan birini çıkarıp modeli tek zincirli yapmak"],
[None,"DNA'nın her basamağında iki baz karşılıklı eşleşir; tek jelibon eşleşmeyi gösteremez.",
 "Bazlar dört çeşittir; renkler aynı olursa farklı bazlar gösterilemez.",
 "DNA çift zincirlidir; tek zincirli model yapıyı yanlış gösterir."],
"Mina'nın modelinde iki zincir (meyankökleri), karşılıklı eşleşen bazlar (iki jelibonlu kürdanlar) ve dört farklı renkte baz doğru gösterilmiştir. Ancak model masada düz bir merdiven gibi durmaktadır; DNA'nın iki zinciri birbiri etrafında dönerek sarmal oluşturur. Modelin eksiği bu sarmal biçimdir; diğer seçenekler modelin doğru olan özelliklerini bozar.","P06")
# 7
def _uv(ax):
    t=[0,10,20,30,40,50]; y=[0,1,3,6,10,15]
    ax.plot(t,y,"-o",c="#c62828")
    for a,b in zip(t,y): ax.text(a,b+.7,str(b),ha="center",fontsize=9)
    ax.set_xticks(t); ax.set_ylim(0,18); ax.set_yticks(range(0,19,3)); ax.set_xlabel("UV ışığına maruz kalma süresi (dakika)",fontsize=9.5); ax.set_ylabel("Onarılamayan DNA hatası\n(her 1000 hücrede)",fontsize=9.5)
    ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
def _p70(ax):
    D=[("K",[30,30,20,20]),("L",[22,22,28,28]),("M",[31,24,27,18]),("N",[18,18,32,32])]
    for j,(b,c) in enumerate(zip("ATGC",("#ef9a9a","#90caf9","#a5d6a7","#fff176"))):
        for i,(_,v) in enumerate(D):
            ax.bar(i+(j-1.5)*.21,v[j],.2,color=c,ec="#222",label={"A":"Adenin","T":"Timin","G":"Guanin","C":"Sitozin"}[b] if i==0 else None); ax.text(i+(j-1.5)*.21,v[j]+.6,str(v[j]),ha="center",fontsize=8.5)
    ax.set_xticks(range(4)); ax.set_xticklabels([f"{a} örneği" for a,_ in D]); ax.set_ylim(0,45); ax.set_ylabel("DNA'daki bazların oranı (%)"); ax.legend(fontsize=8.5,ncol=4,loc="upper center"); ax.spines[["top","right"]].set_visible(False)
CIZ["P70"]=(_p70,(6,3.0))
q("veri_yorumlama","grafikli","orta",
"Canlıların DNA'sı çift zincirlidir; ancak bazı virüslerin DNA'sı tek zincirlidir. Bir araştırmacı, etiketleri silinmiş dört DNA örneğindeki bazların oranını ölçüyor. Örneklerden yalnız biri tek zincirli DNA taşıyan bir virüse ait.\n\n**Araştırmacının ölçümlerine göre virüse ait örnek hangisidir?**",
["K","L","M","N"],
["Oranların ikişer ikişer eşit olmasını tek zincir belirtisi sanır; bu eşitlik tersine çift zincirde bazların eşleştiğini gösterir.",
 "Dört bazın birbirine yakın oranda bulunmasını ölçüt alır; oysa adenin–timin ve guanin–sitozin eşitliğine bakılmalıdır.",None,
 "Guanin ve sitozinin adenin ve timinden çok fazla olmasını aykırı sanır; çiftlerin kendi içinde eşit olması yeterlidir."],
"Çift zincirli DNA'da her adeninin karşısında timin, her guaninin karşısında sitozin bulunur; bu yüzden adenin ile timin, guanin ile sitozin oranları eşit olur. K, L ve N örneklerinde bu eşitlik vardır. M'de adenin %31, timin %24; guanin %27, sitozin %18'dir. Bazlar karşılıklı eşleşmediği için M tek zincirli DNA'dır.","P70",sira=True,dogru="M",kurgu="KG10",islev="Öğrenci örneklerdeki baz oranları bilgisini yalnız görselden alır.")
# 8
GEM["P08"]=("""One panel: an old black-and-white scientific X-ray diffraction photograph style image, square format with a dark grey background. In the centre, a clear symmetric X-shaped (cross-shaped) pattern made of short dark horizontal dashes/smudges arranged in two crossing diagonal arms, with a blank diamond-shaped region at the top and bottom. Slightly blurred, scientific photograph look. No text, no numbers, no scale bar, no letters.""",[])
q("neden_sonuc","görselli","orta",
"Rosalind Franklin, 1952 yılında DNA liflerine X ışınları göndererek ışınların saçılma desenini fotoğraflamıştır. O yıllarda düz çubuk biçimli moleküllerin yatay ve paralel çizgilerden oluşan, sarmal (helezon) moleküllerin ise çapraz kollardan oluşan bir desen verdiği biliniyordu.\n\n**Franklin'in fotoğrafı, Watson ve Crick'in DNA modelinin hangi özelliğine kanıt oluşturmuştur?**",
["DNA'nın sarmal biçimde olmasına","DNA'da dört çeşit baz bulunmasına","Adeninin timinle eşleşmesine","DNA'nın hücre çekirdeğinde bulunmasına"],
[None,"Fotoğraf molekülün biçimi hakkında bilgi verir; bazların çeşidini göstermez.",
 "Bazların hangi bazla eşleştiği X biçimli desenden çıkarılamaz; bu bilgi başka çalışmalardan gelmiştir.",
 "DNA'nın çekirdekte bulunduğu çok daha önce bilinmektedir; fotoğraf lif hâlindeki DNA ile çekilmiştir."],
"Fotoğraftaki lekeler yatay paralel çizgiler değil, merkezde kesişen çapraz kollar (X biçimi) oluşturur. Metne göre bu desen sarmal moleküllere özgü olduğu için DNA'nın sarmal yapıda olduğu sonucuna varılır. Watson ve Crick, bu kanıtı ve bazların eşleşmesine ilişkin bilgileri birleştirerek ikili sarmal modelini kurmuştur.","P08")
# 9
def _karisik(ax):
    P=[("K","cift"),("L","nuk"),("M","sarmal"),("N","tek")]
    for k,(et,t) in enumerate(P):
        x=k*3.2; ax.add_patch(mp.FancyBboxPatch((x,0),2.9,2.4,boxstyle="round,pad=.04",fc="white",ec="#90a4ae"))
        if t=="cift": _lad(ax,x+.45,1.2,"GATC",s=.6,harf=True,fs=7.5)
        elif t=="nuk": _nuk_buyuk(ax,x+1.2,1.2,"A",s=.75)
        elif t=="sarmal": _sarmal(ax,x+.25,1.2,L=2.4,A=.65,tur=1.5,n=9,lw=2)
        else: _lad(ax,x+.45,1.6,"GATC",alt=None,s=.6,fs=7.5)
        ax.text(x+1.45,-.35,et,ha="center",fontsize=11,weight="bold")
    ax.set_xlim(-.1,12.6); ax.set_ylim(-.7,2.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P09"]=(_karisik,(6.2,1.9))
q("surec_siralama","görselli","kolay",
"Burak, bir DNA modelini adım adım nasıl kurduğunu anlatan dört fotoğrafı karışık sırayla bilgisayarına kaydetmiş.\n\n**Burak'ın fotoğrafları modelin kuruluş sırasına göre dizilirse hangi sıralama elde edilir?**",
["L – N – K – M","N – L – K – M","L – K – N – M","M – K – N – L"],
[None,"Tek zincir, nükleotidler hazırlanmadan kurulamaz; ilk adım tek nükleotidin yapılmasıdır.",
 "Çift zincir, önce tek bir zincir kurulmadan oluşturulamaz; N, K'den önce gelmelidir.",
 "Sıralama tersten yapılmıştır; sarmal yapı modelin son aşamasıdır."],
"Model kurulurken önce fosfat, şeker ve bazdan oluşan tek bir nükleotid hazırlanır (L). Nükleotidler şeker-fosfat kısımlarından birbirine bağlanarak tek zincir oluşturur (N). Bu zincirin karşısına eşleşme kuralına uygun ikinci zincir eklenir (K) ve son olarak iki zincir birbiri etrafında çevrilerek sarmal biçim verilir (M).","P09")
# 10
def _ciftler(ax):
    P=[("A","T"),("G","C"),("T","A"),("C","T")]
    for k,(u,a) in enumerate(P):
        x=k*1.9; _baz(ax,x,.05,1.0,u,fs=12,w=.6); _baz(ax,x,-.05,-1.0,a,fs=12,w=.6)
        _seker(ax,x,1.2,.22); _seker(ax,x,-1.2,.22); _no(ax,x,-1.75,str(k+1))
    ax.set_xlim(-.6,6.3); ax.set_ylim(-2.1,1.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P10"]=(_ciftler,(4.0,2.2))
q("olumsuz_kok","görselli","kolay",
"Bir müzenin genetik bölümünde, DNA'nın basamaklarını gösteren dört parça vitrinde sergileniyor. Rehber, parçalardan birinin gerçek bir DNA'da bulunamayacağını söylüyor.\n\n**Vitrindeki parçalardan hangisi bir DNA molekülünde <u>bulunamaz</u>?**",
["4","1","2","3"],
[None,"Adenin ile timin eşleşir; 1 numaralı basamak DNA'da bulunur.",
 "Guanin ile sitozin eşleşir; 2 numaralı basamak DNA'da bulunur.",
 "Timin ile adeninin eşleşmesi A–T eşleşmesiyle aynıdır; yalnız zincirlerdeki yerleri değişmiştir."],
"DNA'da adenin yalnız timinle, guanin yalnız sitozinle eşleşir. 1 (A–T), 2 (G–C) ve 3 (T–A) numaralı basamaklar bu kurala uyar; 3'te yalnız bazların hangi zincirde olduğu değişmiştir. 4 numaralı basamakta sitozin timinle eşleştirilmiştir; bu eşleşme DNA'da bulunmaz.","P10")

# 11
CIZ["P11"]=dna("ATTGCAG",gen=(4.4,2.4))
q("oncullu","öncüllü","zor",
"Bir öğretmen, tahtaya yansıttığı DNA modeline bakan öğrencilerinden modelle ilgili yargılar yazmalarını istiyor.\n\nI. İki zincirdeki bazlar eşleşme kuralına göre birbirini tamamlar.\nII. Merdivenin kenarları şeker ve fosfatların art arda bağlanmasıyla oluşmuştur.\nIII. Modelde üst zincirinde adenin bulunan her basamağın alt zincirinde guanin vardır.\n\n**Modele göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; modelde kenarlarda fosfat ve şekerler sırayla dizilidir.",None,"Modelde adeninin karşısında timin vardır; III yanlıştır.","I de doğrudur; III ise modelle çelişir."],
"Modelde her basamakta A'nın karşısında T, G'nin karşısında C, T'nin karşısında A, C'nin karşısında G vardır; zincirler birbirini tamamlar (I). Kenarlarda yuvarlak fosfatlar ve beşgen şekerler art arda bağlanmıştır (II). Üst zincirde A bulunan iki basamağın alt zincirinde T vardır; adenin guaninle eşleşmez (III yanlış).","P11",sira=True,dogru="I ve II")
# 12
q("gorus_degerlendirme","bağlam","orta",
"Fen dersinde öğrenciler DNA'nın yapısını tartışıyor.\nHakan: \"DNA'nın iki zinciri, aynı bazlardan oluşan birbirinin aynısı iki zincirdir.\"\nSena: \"Bir zincirin baz dizilişi biliniyorsa diğer zincirin dizilişi de bulunabilir.\"\nYiğit: \"Nükleotidler arasındaki bağlar sayesinde hem zincirler hem de basamaklar bir arada durur.\"\n\n**Hangi öğrencilerin görüşü bilimsel olarak doğrudur?**",
["Sena ve Yiğit","Yalnız Hakan","Yalnız Sena","Hakan ve Yiğit"],
[None,"İki zincir aynı değildir; adeninin karşısında timin, guaninin karşısında sitozin bulunur.",
 "Yiğit de haklıdır; zincirdeki nükleotidler ve karşılıklı bazlar birbirine bağlarla tutunur.",
 "Hakan yanılır; zincirler birbirinin aynısı değil, tamamlayıcısıdır."],
"DNA'nın iki zinciri birbirinin aynısı değildir; bir zincirde A bulunan yerde diğerinde T, G bulunan yerde C bulunur. Bu tamamlayıcılık sayesinde bir zincirin dizilişinden diğeri bulunabilir; Sena haklıdır. Bir zincirdeki nükleotidler birbirine, karşılıklı bazlar da birbirine bağlarla tutunur; Yiğit de haklıdır. Hakan zincirlerin tamamlayıcı olduğunu gözden kaçırmıştır.")
# 13
def _iki_model(ax):
    # K: bazlar dışarıda, kenarlar içte
    x0=0
    for i,b in enumerate("GATC"):
        x=x0+i; ax.plot([x-.45,x+.55 if i<3 else x],[.15,.15],c=ESKI,lw=2.5); ax.plot([x-.45,x+.55 if i<3 else x],[-.15,-.15],c=ESKI,lw=2.5)
        _fosfat(ax,x-.45,.15,.11); _seker(ax,x,.15,.18); _fosfat(ax,x-.45,-.15,.11); _seker(ax,x,-.15,.18)
        _baz(ax,x,.33,1.15,b,fs=9); _baz(ax,x,-.33,-1.15,ES[b],fs=9)
    ax.text(1.5,-1.6,"K modeli",ha="center",fontsize=10,weight="bold")
    _lad(ax,5.6,0,"GATC"); ax.text(7.1,-1.6,"L modeli",ha="center",fontsize=10,weight="bold")
    ax.set_xlim(-.8,9.6); ax.set_ylim(-1.9,1.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P13"]=(_iki_model,(5.6,2.2))
q("karsilastirma","görselli","orta",
"Bilim olimpiyatına hazırlanan iki öğrenci, aynı parçaları kullanarak K ve L adlı iki DNA modeli kuruyor. Modellerde parçaların yerleri farklı.\n\n**Hangi model DNA'nın yapısını doğru gösterir ve bunun gerekçesi nedir?**",
["L; şeker-fosfat zincirleri dışta, bazlar içte karşılıklı eşleşmiştir.","K; bazlar dışarıda olduğu için daha kolay görülür.","L; her basamakta iki şeker karşılıklı eşleşmiştir.","K; şeker ve fosfatlar ortada birbirine bağlanmıştır."],
[None,"Bazların kolay görülmesi modelin doğruluğunu belirlemez; DNA'da bazlar iki zincirin arasındadır.",
 "L doğru seçilmiş ama gerekçe yanlıştır; basamaklarda şekerler değil bazlar eşleşir.",
 "DNA'da şeker-fosfat zincirleri ortada değil, merdivenin kenarlarında yer alır."],
"DNA bir merdivene benzer: kenarları şeker ve fosfatların art arda bağlanmasıyla oluşan iki zincir, basamakları ise bu zincirlerden içeri doğru uzanıp karşılıklı eşleşen bazlardır. L modelinde bu düzen doğru kurulmuştur. K modelinde şeker-fosfat zincirleri ortaya, bazlar dışa yerleştirilmiştir; bu durumda bazlar karşılıklı eşleşemez.","P13")
# 14
q("varsayim","bağlam","zor",
"DNA'da adenin yalnız timinle, guanin yalnız sitozinle eşleşir. Bir öğrenci, \"Bu kural olmasaydı ve her baz herhangi bir bazla eşleşebilseydi ne olurdu?\" diye merak ediyor.\n\n**Öğrencinin sorusuna verilebilecek en uygun yanıt aşağıdakilerden hangisidir?**",
["Bir zincirden diğerinin dizilişi kesin olarak bulunamazdı.","DNA'daki nükleotid çeşidi dörtten fazla olurdu.","DNA tek zincirli bir molekül olurdu.","Şeker ve fosfatlar basamakları oluştururdu."],
[None,"Eşleşme kuralı nükleotid çeşidini belirlemez; çeşit sayısı yine dört olurdu.",
 "Varsayımda bazlar yine eşleşmektedir; iki zincir yine olurdu, yalnız tamamlayıcı olmazdı.",
 "Eşleşme kuralının ortadan kalkması merdivenin kenar ve basamaklarının yerini değiştirmez."],
"Eşleşme kuralı sayesinde zincirler birbirini tamamlar: bir zincirde A varsa karşısında mutlaka T, G varsa mutlaka C bulunur. Her baz her bazla eşleşebilseydi, örneğin A'nın karşısında A, G ya da C de olabilirdi; bu durumda bir zincirin dizilişi bilindiğinde diğeri kesin olarak yazılamazdı. Diğer seçenekler kuralın kaldırılmasını DNA'nın temel yapısının değişmesiyle karıştırır.",kurgu="KG5")
# 15
CIZ["P15"]=agac(["DNA iki zincirlidir.","Adenin, guaninle eşleşir.","DNA sarmal yapıdadır.","Nükleotidlerin hepsinde aynı baz bulunur.",
 "Zincirin kenarlarını şeker ve fosfat oluşturur.","Bazlar zincirin dış kısmında yer alır.","DNA'da dört çeşit nükleotid vardır."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P15",kurgu="KG4",
 k="Boncuklarla DNA modeli yapan Poyraz ile Asya, molaya çıkınca bir dallanmış ağaç çözüyor. Poyraz 2. çıkışa, Asya 4. çıkışa ulaşıyor ve ikisi de kendi yolunun hatasız olduğunu savunuyor.\n\n**Poyraz ile Asya'nın yolları için hangisi doğrudur?**",
 s=["İkisi de birer hata yapmış, yolları adenin–guanin ifadesinde ayrılmıştır.",
 "Yalnız Poyraz hata yapmış, yolları adenin–guanin ifadesinde ayrılmıştır.",
 "Yalnız Asya hata yapmış, yolları şeker ve fosfat ifadesinde ayrılmıştır.",
 "İkisi de birer hata yapmış, yolları sarmal yapı ifadesinde ayrılmıştır."],
 cel=[None,
 "Asya'nın son kutuda şeker ve fosfat ifadesine Y dediği, yani bu doğru ifadede yanıldığı gözden kaçmıştır.",
 "Şeker ve fosfat ifadesine yalnız Asya gelmiştir; yollar ondan önce ayrılmıştır ve Poyraz'ın da hatası vardır.",
 "Sarmal yapı kutusuna ilk ifadede Y diyenler gelir; iki öğrenci de ilk ifadeye D demiştir."],
 coz="Poyraz'ın yolu D, D, Y; Asya'nın yolu D, Y, Y'dir; \"Adenin, guaninle eşleşir.\" ifadesinde ayrılmışlardır. Adenin timinle eşleştiği için burada D diyen Poyraz yanılmıştır; sonraki kararı doğrudur. Asya burada doğru karar vermiş, ama zincirin kenarlarını şeker ve fosfatın oluşturduğu ifadesine Y diyerek yanılmıştır. Her birinin bir hatası vardır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 16
q("dy_dizisi","bağlam","orta",
"Bir çalışma kâğıdında DNA'nın yapısıyla ilgili dört ifade yer alıyor:\n• DNA'da oluşan hatalar hücredeki onarım sistemleriyle düzeltilebilir.\n• DNA'da oluşan hataların hepsi mutlaka onarılır.\n• Onarılamayan hatalar DNA'da kalıcı değişikliklere yol açabilir.\n• DNA'nın iki zinciri aynı baz dizilişine sahiptir.\n\n**İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak işaretlendiğinde hangi sıralama elde edilir?**",
["D, Y, D, Y","D, D, D, Y","D, Y, Y, Y","Y, Y, D, D"],
[None,"Hataların bir kısmı onarılamaz; ikinci ifade yanlıştır.",
 "Onarılamayan hatalar kalıcı değişikliklere yol açabilir; üçüncü ifade doğrudur.",
 "Hücrede onarım sistemleri vardır; ayrıca iki zincir aynı değil, tamamlayıcıdır."],
"Hücrelerde DNA'daki hataları düzelten onarım sistemleri vardır (D); ancak bu sistemler her hatayı düzeltemez (Y). Onarılamayan hatalar DNA'da kalıcı değişikliklere, yani mutasyonlara yol açabilir (D). DNA'nın iki zinciri aynı değil, eşleşme kuralına göre birbirini tamamlayan dizilişlere sahiptir (Y).")
# 17
def _oneriler(ax):
    for k in range(4):
        x=k*3.3; ax.add_patch(mp.FancyBboxPatch((x,0),3.0,2.4,boxstyle="round,pad=.04",fc="white",ec="#90a4ae"))
        if k==0: _lad(ax,x+.45,1.2,"GATCA",s=.5,fs=7)
        elif k==1: _sarmal(ax,x+.2,1.2,L=2.6,A=.7,tur=1.5,n=9,lw=2)
        elif k==2:
            xx=np.linspace(0,2.6,200); ax.plot(x+.2+xx,1.2+.7*np.sin(2*np.pi*1.5*xx/2.6),c="#5d4037",lw=2)
            for j in range(9):
                t=(j+.5)*2.6/9; a=.7*np.sin(2*np.pi*1.5*t/2.6); ax.plot([x+.2+t,x+.2+t],[1.2+a,1.2+a*.15],c=BR["ATGCGTACC"[j]],lw=3.5,solid_capstyle="butt")
        else: _sarmal(ax,x+.2,1.2,L=2.6,A=.7,tur=1.5,n=9,lw=2,ayni=True)
        _no(ax,x+1.5,-.35,str(k+1))
    ax.set_xlim(-.1,13.2); ax.set_ylim(-.75,2.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P17"]=(_oneriler,(6.2,1.6))
q("karar_tercih","görselli","orta",
"Okul müzesi için büyük bir DNA modeli yapılacak. Müze sorumlusu, modelin \"çift zincirli, sarmal ve bazları doğru eşleşmiş\" olmasını istiyor. Öğrencilerin gönderdiği dört taslakta bazlar renklerle gösterilmiş; aynı renk aynı bazı temsil ediyor.\n\n**Müze sorumlusunun seçmesi gereken taslak hangisidir?**",
["2","1","3","4"],
[None,"1. taslak çift zincirli ve doğru eşleşmiş ama düzdür; sarmal biçimi yoktur.",
 "3. taslak sarmaldır ama tek zincirlidir; bazların karşısında eşleşecek ikinci zincir yoktur.",
 "4. taslak sarmal ve çift zincirlidir ama her basamakta iki yarı aynı renktedir, yani aynı baz kendisiyle eşleştirilmiştir."],
"İstenen üç özellik birlikte aranır. 1. taslak düz olduğu için, 3. taslak tek zincirli olduğu için elenir. 4. taslakta her basamağın iki yarısı aynı renktedir; bu, bir bazın kendi türüyle eşleştiği anlamına gelir ve DNA'da böyle bir eşleşme yoktur. 2. taslak hem çift zincirli hem sarmaldır ve basamaklarda farklı renkteki bazlar kurala uygun eşleşmiştir.","P17")
# 18
q("hata_bulma","bağlam","zor",
"Kuzey'in DNA ile ilgili defter notu şöyledir:\n(1) DNA, nükleotidlerden oluşan iki zincirli bir moleküldür.\n(2) Bir zincirdeki nükleotidler şeker ve fosfat kısımlarıyla birbirine bağlanır.\n(3) Karşılıklı zincirlerde her baz kendi türünden bir bazla eşleşir.\n(4) İki zincir birbiri etrafında dönerek sarmal bir yapı oluşturur.\n\n**Kuzey'in notundaki bilimsel hata hangi numaralı cümlededir?**",
["3","1","2","4"],
[None,"DNA nükleotidlerden oluşan iki zincirli bir moleküldür; cümle doğrudur.",
 "Zincirin kenarı şeker ve fosfatların art arda bağlanmasıyla oluşur; cümle doğrudur.",
 "DNA'nın ikili sarmal yapısı doğru anlatılmıştır."],
"Karşılıklı zincirlerdeki bazlar kendi türleriyle değil, belirli bir kurala göre farklı bir bazla eşleşir: adenin timinle, guanin sitozinle. 3. cümle bu kuralı yanlış verir; \"adenin adeninle eşleşir\" anlamına gelir. Cümle \"Adenin timinle, guanin sitozinle eşleşir.\" biçiminde düzeltilmelidir. Diğer cümleler DNA'nın yapısını doğru anlatır.")
# 19
CIZ["P19"]=sarmal_ciz(L=8,A=.9,tur=2,n=16,numara=[("1",1.0,-.9,1.0,-1.45),("2",(5+.5)*8/16,.25,3.5,1.4)])
q("kavram_iliskisi","görselli","kolay",
"Bir biyoloji kitabındaki ikili sarmal çiziminde iki yer numaralandırılmış.\n\n**Çizimdeki 1 ve 2 numaralı kısımlar sırasıyla neyi temsil eder?**",
["Şeker-fosfat zinciri – Baz çifti","Baz çifti – Şeker-fosfat zinciri","Gen – Nükleotid","Kromozom – Şeker-fosfat zinciri"],
[None,"Sarmalı oluşturan kıvrımlı çizgiler kenarlardır; basamaklar ise baz çiftleridir. Sıra ters çevrilmiştir.",
 "Çizim bir DNA parçasının yapısını gösterir; kıvrımlı çizgi bir gen değildir.",
 "Kromozom DNA'nın paketlenmiş hâlidir; sarmalın kenarı değildir."],
"İkili sarmal çiziminde birbiri etrafında dönen iki kıvrımlı çizgi, şeker ve fosfatların art arda bağlanmasıyla oluşan zincirlerdir (1). Bu zincirleri birbirine bağlayan renkli basamaklar ise karşılıklı eşleşmiş iki bazdan oluşan baz çiftleridir (2). B seçeneği merdiven benzetmesinde kenar ile basamağı karıştıran öğrencinin seçimidir.","P19")
# 20
q("neden_sonuc","uzun şıklı","orta",
"Bir genetik laboratuvarında yalnızca tek bir DNA zincirinin baz dizilişi okunuyor. Uzman, okunan bu diziden yararlanarak karşı zincirin dizilişini de rapora yazıyor.\n\n**Uzmanın karşı zinciri okumadan yazabilmesinin nedeni aşağıdakilerden hangisidir?**",
["Bazlar belirli bir kurala göre eşleştiği için iki zincir birbirini tamamlar.",
 "DNA'nın iki zinciri birbirinin aynısı olduğu için okunan dizi aynen yazılır.",
 "Her zincirde dört çeşit nükleotidden yalnız biri bulunduğu için tahmin edilebilir.",
 "Şeker ve fosfatların dizilişi bilindiği için bazların yeri kendiliğinden belirlenir."],
[None,"İki zincir aynı değildir; A'nın karşısında T, G'nin karşısında C bulunur.",
 "Bir zincirde dört çeşit nükleotidin hepsi bulunabilir; karşı zincir eşleşme kuralıyla bulunur.",
 "Şeker ve fosfatlar bütün nükleotidlerde aynıdır; baz dizilişi hakkında bilgi vermez."],
"DNA'da adenin yalnız timinle, guanin yalnız sitozinle eşleşir. Bu kural nedeniyle bir zincirin her bazının karşısına hangi bazın geleceği kesindir ve iki zincir birbirini tamamlar. Uzman okunan dizinin her bazının eşini yazarak karşı zinciri bulur. B seçeneği, zincirlerin tamamlayıcı değil özdeş olduğunu sanan öğrencinin seçimidir.")
# 21
def _onarim(ax):
    x=np.arange(4); n=[0,1,3,6]; b=[0,12,25,40]
    ax.bar(x-.18,n,.36,color="#43a047",ec="#222",label="Onarım sistemi çalışan hücreler")
    ax.bar(x+.18,b,.36,color="#e53935",ec="#222",label="Onarım sistemi bozuk hücreler")
    for i in range(4): ax.text(i-.18,n[i]+.8,str(n[i]),ha="center",fontsize=9); ax.text(i+.18,b[i]+.8,str(b[i]),ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(["0","10","20","30"]); ax.set_xlabel("UV ışığında kalma süresi (dakika)",fontsize=9.5)
    ax.set_ylabel("Onarılamayan DNA hatası\n(her 1000 hücrede)",fontsize=9.5); ax.set_ylim(0,46); ax.legend(fontsize=8.6,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
CIZ["P21"]=(_onarim,(5.6,3.1))
q("veri_yorumlama","grafikli","zor",
"Bir araştırma grubu, DNA onarım sistemi normal çalışan ve bu sistemi bozuk olan iki tür maya hücresini aynı sürelerle UV ışığına maruz bırakıyor. Bir gün sonra onarılamadan kalan DNA hatalarını sayıyor.\n\n**Grafikteki sonuçlardan hangi çıkarım yapılabilir?**",
["Hücrelerdeki onarım sistemi, UV ışığının DNA'da oluşturduğu hataların çoğunu düzeltir.","Onarım sistemi bozuk hücrelerde UV ışığı DNA'da hata oluşturmaz.","Onarım sistemi çalışan hücrelerde DNA'daki bütün hatalar düzeltilir.","UV ışığında kalma süresi DNA'daki hata sayısını etkilemez."],
[None,"Onarım sistemi bozuk hücrelerde en çok onarılamayan hata vardır; UV ışığı bu hücrelerde de hata oluşturmuştur.",
 "Onarım sistemi çalışan hücrelerde de 10, 20 ve 30 dakikada onarılamayan hatalar kalmıştır.",
 "İki hücre türünde de süre uzadıkça onarılamayan hata sayısı artmıştır."],
"Aynı UV süresinde onarım sistemi bozuk hücrelerde onarılamayan hata sayısı çok daha fazladır; örneğin 30 dakikada 40'a karşılık 6. İki hücre türü aynı ışığa maruz kaldığı için oluşan hata miktarının benzer olduğu, farkın onarım sisteminden kaynaklandığı sonucuna varılır. C seçeneği güçlü çeldiricidir; onarım sistemi çalışan hücrelerde de az sayıda hata onarılamadan kalmıştır.","P21")
# 22
CIZ["P22"]=tab(["Konum","1. zincirdeki baz","2. zincirdeki baz"],[["1","A","T"],["2","C","G"],["3","C","G"],["4","T","A"],["5","G","C"],["6","A","T"]],gen=(4.4,2.6),sut=[.24,.38,.38])
q("hipotez_sinama","tablolu","zor",
"Bir öğrenci, \"DNA'nın iki zinciri birbirinin aynısıdır.\" hipotezini savunuyor. Öğretmeni, bir DNA parçasının iki zincirinde aynı konumlardaki bazların okunduğu bir tablo gösteriyor.\n\n**Tablodaki veriler öğrencinin hipotezi hakkında ne gösterir?**",
["Hipotezi çürütür; her konumda iki zincirdeki bazlar farklıdır ve A–T, C–G biçiminde eşleşir.",
 "Hipotezi destekler; iki zincirde de dört çeşit baz bulunur.",
 "Hipotezi çürütür; iki zincirdeki bazlar rastgele dizilmiştir.",
 "Hipotez hakkında bilgi vermez; yalnızca altı konum incelenmiştir."],
[None,"İki zincirde de dört çeşit baz bulunması zincirlerin aynı olduğunu göstermez; aynı konumdaki bazlar farklıdır.",
 "Sonuç doğru ama gerekçe yanlıştır; bazlar rastgele değil, A–T ve C–G kuralına göre dizilmiştir.",
 "Altı konumun hiçbirinde iki zincirin bazı aynı değildir; bu veri hipotezi çürütmeye yeter."],
"Hipoteze göre aynı konumdaki bazlar iki zincirde aynı olmalıdır. Tabloda ise hiçbir konumda bazlar aynı değildir: 1. zincirde A olan her yerde 2. zincirde T, C olan her yerde G bulunur. Bu veriler hipotezi çürütür ve zincirlerin eşleşme kuralına göre birbirini tamamladığını gösterir. C seçeneği farkı görür ama düzenli eşleşmeyi gözden kaçırır.","P22")

# 23
GEM["P23"]=("""One panel: a close-up of a long metal zipper lying flat on a white table, top view, clean illustration. The lower half of the zipper is closed: the identical metal teeth from the left and right tapes interlock neatly in a straight row. The upper half is open: the two fabric tapes are pulled apart in a V shape so the separate rows of identical teeth on each side are clearly visible. The zipper slider sits in the middle where the closed part meets the open part. All teeth are exactly the same shape, size and colour (silver). No hands, no text, no numbers.""",[])
q("model_benzetme","görselli","zor",
"Bir öğretmen, DNA'nın iki zincirini ve bu zincirlerin karşılıklı bazlarla birbirine tutunmasını bir fermuarla anlatıyor. Fermuarın iki kumaş şeridi zincirlere, karşılıklı kenetlenen dişler bazlara karşılık geliyor.\n\n**Öğretmenin fermuar benzetmesinin DNA'yı açıklamakta yetersiz kaldığı yön hangisidir?**",
["Fermuarın bütün dişleri aynıdır ve her diş karşısındakiyle kenetlenebilir; DNA'da bazlar dört çeşittir ve yalnız belirli bazlar eşleşir.",
 "Fermuarın iki şeridi birbirinden ayrılabilir; DNA'nın iki zinciri ise hiçbir zaman ayrılamaz.",
 "Fermuarda dişler iki şeridin arasında yer alır; DNA'da ise bazlar zincirlerin dış yüzündedir.",
 "Fermuarda iki şerit vardır; DNA ise tek zincirli bir moleküldür."],
[None,"DNA'nın iki zinciri, örneğin hücre bölünmeden önce birbirinden ayrılabilir; bu yön benzetmeyle uyumludur.",
 "DNA'da da bazlar iki zincirin arasında yer alır; benzetmenin bu yönü doğrudur.",
 "DNA iki zincirlidir; iki şerit bu özelliği doğru temsil eder."],
"Fermuar benzetmesi iki zinciri, zincirlerin arasında karşılıklı kenetlenen yapıları ve zincirlerin ayrılabilmesini başarıyla gösterir. Ancak resimdeki fermuarın bütün dişleri aynı biçim ve renktedir; herhangi bir diş karşısındaki herhangi bir dişle kenetlenebilir. DNA'da ise dört çeşit baz vardır ve adenin yalnız timinle, guanin yalnız sitozinle eşleşir; fermuar bu eşleşme kuralını gösteremez.","P23")
# 24
CIZ["P71"]=tab(["Paket","Fosfat boncuğu","Şeker boncuğu","Baz parçası"],[["K","6","6","12"],["L","12","12","6"],["M","12","12","12"],["N","12","6","12"]],gen=(5.4,2.2))
q("kural_uygulama","tablolu","kolay",
"Nil, çift zincirli ve altı basamaklı bir DNA modeli yapacak. Kırtasiyede içindeki parça sayıları farklı dört hazır paket var; Nil, modeli hiç parça artmadan ve eksik kalmadan bitirmek istiyor.\n\n**Nil'in hangi paketi alması gerekir?**",
["K","L","M","N"],
["Kenarları tek zincir gibi düşünür: altı basamak için altı fosfat ve altı şeker yeter sanır; ikinci zincirin kenarı eksik kalır.",
 "Her basamağı tek baz sayar; altı basamakta karşılıklı eşleşen 12 baz bulunur.",None,
 "Şekerlerin iki zincirde ortak kullanıldığını sanır; her nükleotidin kendi şekeri vardır."],
"Her basamakta karşılıklı iki baz vardır; altı basamakta 6 · 2 = 12 baz bulunur. Her baz bir nükleotidin parçasıdır, yani modelde 12 nükleotid vardır. Her nükleotidde bir fosfat ve bir şeker de bulunduğu için 12 fosfat, 12 şeker ve 12 baz gerekir. Bu sayılar yalnız M paketindedir.","P71",sira=True,dogru="M",kurgu="KG8",islev="Öğrenci paketlerdeki parça sayıları bilgisini yalnız görselden alır.")
# 25
q("model_degerlendirme","bağlam","kolay",
"Okulun fen laboratuvarındaki büyük DNA modeli taşınırken bozulmuş. Fen kulübü, modelin düşen ve kayan parçalarını onarmak için dört işlem planlıyor; danışman öğretmen bunlardan birini durduruyor.\n\n**Öğretmenin durdurduğu işlem aşağıdakilerden hangisidir?**",
["Eşi kopan adenin parçasının karşısına guanin parçası takmak","Eşi kopan sitozin parçasının karşısına guanin parçası takmak","Düşen fosfat boncuğunu iki şeker boncuğunun arasına takmak","Düzleşen iki kenarı yeniden birbirinin etrafında döndürmek"],
[None,"Guanin ile sitozinin eşleşmediğini sanır; bu iki baz DNA'da karşılıklı bulunur, işlem doğrudur.",
 "Zincirin kenarında yalnız şeker bulunduğunu sanır; kenarda fosfat ve şekerler sırayla dizilir, işlem doğrudur.",
 "DNA'nın düz bir merdiven olduğunu sanır; iki zincir birbirinin etrafında dönerek sarmal oluşturur, işlem doğrudur."],
"Onarılan model DNA'nın yapısına uymalıdır. Sitozinin karşısına guanin gelir, kenarlarda fosfat ve şekerler sırayla dizilir, iki zincir sarmal oluşturur; bu üç işlem doğrudur. Adenin ise guaninle değil timinle eşleşir. Öğretmen, adeninin karşısına guanin takılmasını bu yüzden durdurmuştur.",kurgu="KG4")
# 26
def _zaman(ax):
    E=[(1869,"Miescher: Hücre çekirdeğinden \"nüklein\" adlı maddeyi elde etti."),(1950,"Chargaff: DNA'da adenin miktarının timine, guaninin sitozine eşit olduğunu buldu."),
       (1952,"Franklin: X ışını fotoğrafıyla DNA'nın sarmal yapıda olduğuna dair kanıt elde etti."),(1953,"Watson ve Crick: DNA'nın ikili sarmal modelini önerdi.")]
    ax.plot([0,0],[-.2,3.2],c="#455a64",lw=2)
    for k,(yil,t) in enumerate(E):
        y=3-k; ax.plot(0,y,"o",ms=9,c="#1565c0"); ax.text(-.25,y,str(yil),ha="right",va="center",fontsize=10,weight="bold")
        ax.text(.3,y,textwrap.fill(t,52),ha="left",va="center",fontsize=9)
    ax.set_xlim(-1.4,8.5); ax.set_ylim(-.4,3.4); ax.axis("off")
CIZ["P26"]=(_zaman,(6.0,2.6))
q("bilimin_dogasi","görselli","orta",
"Bir müzedeki zaman çizelgesi, DNA'nın yapısının anlaşılmasına katkı veren bazı çalışmaları gösteriyor.\n\n**Zaman çizelgesine göre Watson ve Crick'in DNA modeli için hangisi söylenebilir?**",
["Daha önce başka bilim insanlarının elde ettiği veriler birleştirilerek kurulmuştur.","Hiçbir ön bilgiye dayanmadan tek bir deneyle bulunmuştur.","Miescher'in çalışmasından önce önerilmiştir.","Franklin'in fotoğrafı bu modelin yanlış olduğunu göstermiştir."],
[None,"Çizelgede modelden önce yapılmış üç çalışma vardır; model bu birikime dayanır.",
 "Miescher'in çalışması 1869'da, model 1953'te yapılmıştır.",
 "Franklin'in fotoğrafı sarmal yapıya kanıt oluşturmuş, modeli desteklemiştir."],
"Çizelgede 1953'teki modelden önce çekirdekten DNA'nın elde edilmesi (1869), baz miktarlarının eşitliği (1950) ve sarmal yapıya ilişkin X ışını kanıtı (1952) yer alır. Watson ve Crick'in modelindeki A–T, G–C eşleşmesi ve sarmal biçim bu bulgularla uyumludur. Bu durum bilimsel bilginin birikimli olarak ve farklı bilim insanlarının katkısıyla oluştuğunu gösterir.","P26")
# 27
def _hata(ax):
    _lad(ax,0,0,"CATGAGGA",alt=list("GTACTTCT"))
    ax.add_patch(mp.Circle((5,0),.85,fc="none",ec="#c62828",lw=2,ls="--",zorder=9))
    ax.text(5,-2.15,"hatalı basamak",ha="center",fontsize=9,color="#c62828",weight="bold")
    ax.text(-.8,1.15,"Eski zincir",ha="right",va="center",fontsize=9,weight="bold"); ax.text(-.8,-1.15,"Yeni zincir",ha="right",va="center",fontsize=9,weight="bold")
    ax.set_xlim(-2.9,7.6); ax.set_ylim(-2.5,1.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P27"]=(_hata,(5.4,2.3))
q("kural_uygulama","görselli","zor",
"Bir hücrenin DNA'sında, yeni oluşan zincirde bir hata fark ediliyor. Hücredeki onarım sistemi, eski zinciri doğru kabul edip yeni zincirdeki hatalı bazı değiştirecek.\n\n**Onarım doğru yapılırsa hatalı basamağın yeni zincirindeki baz hangisi olur ve onarılmazsa ne beklenir?**",
["Sitozin olur; onarılmazsa hata kalıcı bir değişikliğe yol açabilir.",
 "Adenin olur; onarılmazsa hata kendiliğinden kaybolur.",
 "Sitozin olur; onarılmazsa DNA tek zincirli hâle gelir.",
 "Guanin olur; onarılmazsa hücrenin bütün DNA'sı yok olur."],
[None,"Eski zincirdeki G'nin karşısına adenin değil sitozin gelir; ayrıca hatalar kendiliğinden kaybolmaz.",
 "Baz doğru bulunmuştur ama hatalı bir basamak DNA'yı tek zincirli yapmaz; hata dizide kalır.",
 "Guaninin karşısına guanin gelmez; tek bir hata bütün DNA'nın yok olmasına neden olmaz."],
"Çemberle gösterilen basamakta eski zincirde G (guanin), yeni zincirde T (timin) vardır; G ile T eşleşmez. Onarım sistemi eski zinciri esas aldığına göre yeni zincirdeki T, guaninin eşi olan sitozinle değiştirilmelidir. Hata onarılmazsa bu yanlış diziliş DNA'da kalır ve hücre bölündüğünde yeni hücrelere aktarılarak kalıcı bir değişikliğe (mutasyona) yol açabilir.","P27")
# 28
def _dort_nuk(ax):
    for k,b in enumerate("ATGC"):
        _nuk_buyuk(ax,k*3.0+1.0,0,b,s=.7); _no(ax,k*3.0+1.2,-.75,str(k+1))
    ax.set_xlim(-.1,11.9); ax.set_ylim(-1.1,.55); ax.set_aspect("equal"); ax.axis("off")
CIZ["P28"]=(_dort_nuk,(5.8,1.3))
q("karsilastirma","görselli","kolay",
"Bir ders kitabında DNA'da bulunan dört çeşit nükleotidin modelleri yan yana çizilmiş.\n\n**Modellere göre dört nükleotidi birbirinden ayıran kısım hangisidir?**",
["Organik baz","Fosfat","Şeker","Fosfat ve şeker birlikte"],
[None,"Dört modelde de aynı yuvarlak fosfat kullanılmıştır.",
 "Dört modelde de aynı beşgen şeker kullanılmıştır.",
 "Fosfat ve şeker dört nükleotidde ortaktır; değişen yalnız bazdır."],
"Dört modelde de yuvarlak fosfat ve beşgen şeker aynıdır; yalnız dikdörtgen parçalardaki harfler ve renkler değişir. Bu parçalar organik bazlardır: adenin, timin, guanin ve sitozin. Nükleotidler bu yüzden taşıdıkları bazın adıyla anılır, örneğin adenin nükleotidi.","P28")
# 29
GEM["P29"]=("""One panel: a tall modern sculpture of a DNA double helix standing in the entrance hall of a science museum, full view from base to top, clean illustration. Two smooth silver metal ribbons wind around each other in a regular right-handed spiral. Between the two ribbons there are about twenty horizontal rungs; EVERY rung is clearly made of two halves of different colours meeting in the middle: red half always meets blue half, and green half always meets yellow half, in varying order along the height. Some visitors stand far away at the bottom for scale, seen from behind. No text, no labels, no numbers.""",[])
q("gorus_degerlendirme","görselli","orta",
"Müze gezisindeki öğrenciler, girişteki DNA heykelini inceliyor.\nUfuk: \"Birbirine dolanan gümüş şeritler, şeker ve fosfatlardan oluşan iki zinciri temsil ediyor.\"\nGizem: \"Her basamak tek bir bazı temsil ediyor; renkler yalnızca süs için seçilmiş.\"\nKemal: \"Heykel düz bir merdiven gibi yapılsaydı DNA'yı daha doğru gösterirdi.\"\n\n**Heykeli inceleyen rehberin hangi öğrencinin yorumunu doğru bulması beklenir?**",
["Yalnız Ufuk","Yalnız Gizem","Ufuk ve Kemal","Gizem ve Kemal"],
[None,"Heykelde her basamak iki farklı renkten oluşur; bu iki yarı karşılıklı eşleşen iki bazı gösterir.",
 "Kemal yanılır; DNA'nın iki zinciri sarmal biçimdedir, düz merdiven bu özelliği gösteremez.",
 "İki yorum da yanlıştır: basamaklar baz çiftleridir ve DNA sarmal yapıdadır."],
"Heykeldeki iki gümüş şerit birbirine dolanarak ikili sarmal oluşturur; bu şeritler şeker-fosfat zincirlerini temsil eder ve Ufuk haklıdır. Her basamak iki farklı renkten oluşur: kırmızı yalnız maviyle, yeşil yalnız sarıyla buluşur. Bu, iki bazın belirli bir kurala göre eşleşmesini gösterir; Gizem yanılır. Sarmal biçim DNA'nın gerçek yapısı olduğu için Kemal de yanılır.","P29")
# 30
q("deney_tasarimi","bağlam","orta",
"Bir fen öğretmeni, \"Sarmal biçimli üç boyutlu DNA modeliyle ders işleyen öğrenciler, düz çizimle ders işleyenlere göre DNA'nın yapısını daha iyi öğrenir.\" hipotezini iki sınıfta sınamak istiyor.\n\n**Öğretmenin deneyinde iki sınıf arasında farklı olması gereken tek değişken hangisidir?**",
["Derste kullanılan modelin türü","Dersin süresi","Derste anlatılan konu","Ders sonunda uygulanan test"],
[None,"Ders süresi farklı olursa sonuçtaki fark sürenin etkisinden de kaynaklanabilir; süre sabit tutulmalıdır.",
 "İki sınıfa aynı konu anlatılmalıdır; aksi hâlde sonuçlar karşılaştırılamaz.",
 "Öğrenmeyi ölçmek için iki sınıfa aynı test uygulanmalıdır; test ölçülen değişkenin aracıdır."],
"Hipotez, kullanılan modelin türünün öğrenmeye etkisini sınar; bu yüzden bağımsız değişken modelin türüdür ve iki sınıf arasında yalnız bu farklı olmalıdır. Ders süresi, konu ve uygulanan test sabit tutulması gereken kontrol değişkenleridir. Testteki başarı ise ölçülen (bağımlı) değişkendir; D seçeneğindeki gibi farklı testler kullanılırsa sonuçlar karşılaştırılamaz.")
# 31
q("oncullu","öncüllü","zor",
"Watson ve Crick'in 1953'te önerdiği DNA modeliyle ilgili bir öğrenci şu notları alıyor:\n\nI. Model, iki zincirin birbiri etrafında döndüğü sarmal bir yapı önerir.\nII. Modelde bazlar zincirlerin arasında yer alır ve belirli eşleşmeler yapar.\nIII. Model, DNA'da oluşan hataların hiçbir zaman onarılamayacağını gösterir.\n\n**Öğrencinin notlarından hangileri doğrudur?**",
ONC,["II de doğrudur; modelde bazlar içte A–T ve G–C biçiminde eşleşir.",None,"III yanlıştır; DNA'daki hataların çoğu hücredeki onarım sistemleriyle düzeltilir.","I de doğrudur; ayrıca model hataların onarılamayacağını söylemez."],
"Watson ve Crick'in modeli DNA'yı birbiri etrafında dönen iki zincirden oluşan ikili sarmal olarak tanımlar (I). Bu modelde şeker-fosfat zincirleri dışta, bazlar içte yer alır ve adenin timinle, guanin sitozinle eşleşir (II). Model DNA'nın yapısını açıklar; hataların onarılamayacağına dair bir şey söylemez. Üstelik hücrelerde hataların çoğunu düzelten onarım sistemleri vardır.",None,sira=True,dogru="I ve II")
# 32
q("karar_tercih","uzun şıklı","kolay",
"Elçin, DNA modelinde bazları temsil etmek için kullanacağı boncukları seçiyor.\n\n**Elçin'in boncuk seçimi için en uygun karar hangisidir?**",
["Dört farklı renk boncuk seçmek; çünkü DNA'da dört çeşit baz vardır ve eşleşen bazlar farklı renkle gösterilebilir.",
 "Tek renk boncuk seçmek; çünkü DNA'daki bütün bazlar aynı yapıdadır.",
 "İki farklı renk boncuk seçmek; çünkü DNA'da yalnız iki çeşit baz vardır.",
 "Sekiz farklı renk boncuk seçmek; çünkü iki zincirdeki bazlar birbirinden tamamen farklıdır."],
[None,"Bazlar aynı değildir; adenin, timin, guanin ve sitozin farklı bazlardır.",
 "DNA'da iki değil, dört çeşit baz bulunur.",
 "İki zincirde de aynı dört çeşit baz kullanılır; sekiz çeşit baz yoktur."],
"DNA'da adenin, timin, guanin ve sitozin olmak üzere dört çeşit baz vardır ve iki zincirde de aynı dört baz kullanılır. Bu nedenle model için dört farklı renk yeterlidir; her renk bir bazı temsil eder ve basamaklarda A–T, G–C eşleşmeleri farklı renk çiftleriyle kolayca görülür. D seçeneği iki zincirin farklı baz çeşitleri taşıdığı yanılgısına dayanır.")
# 33
def _renkli(ax):
    u="GTCAAGTC"; _lad(ax,0,0,u,alt=[ES[b] if i!=5 else " " for i,b in enumerate(u)],harf=False)
    x=5; yy=-1.15; _fosfat(ax,x-.45,yy,.12); _seker(ax,x,yy,.2)
    ax.add_patch(mp.Rectangle((x-.19,yy+.2),.38,.91,fc="white",ec="#333",ls="--",lw=1.2,zorder=3)); ax.text(x,yy+.65,"X",ha="center",va="center",fontsize=11,weight="bold",color="#c62828")
    ax.plot([-.45,7.0],[-1.15,-1.15],c=ESKI,lw=2.8,zorder=1)
    for j,(b,ad) in enumerate((("A","Adenin"),("T","Timin"),("G","Guanin"),("C","Sitozin"))):
        ax.add_patch(mp.Rectangle((j*2.0-.6,-2.05),.35,.3,fc=BR[b],ec="#333")); ax.text(j*2.0-.15,-1.9,ad,va="center",fontsize=9)
    ax.set_xlim(-.9,7.7); ax.set_ylim(-2.3,1.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P33"]=(_renkli,(5.0,2.4))
q("kural_uygulama","görselli","orta",
"Defne, renkli kartonlarla hazırladığı DNA modelinde bazların harflerini yazmamış; her bazı modelin altındaki göstergede belirtilen renkle göstermiş. Alt zincirdeki bir bazı henüz takmadığı yeri X ile işaretlemiş.\n\n**Modele göre üst zincirin soldan sağa baz dizilişi ve X yerine takılması gereken baz hangi seçenekte doğru verilmiştir?**",
["G T C A A G T C – Sitozin","C A G T T C A G – Sitozin","G T C A A G T C – Guanin","G A C T T G A C – Adenin"],
[None,"Bu diziliş alt zincire aittir; ayrıca soru üst zinciri sormaktadır.",
 "Üst zincir doğru okunmuştur; ancak X'in karşısında guanin olduğu için X sitozin olmalıdır.",
 "Timin (mavi) ile adenin (kırmızı) karıştırılmıştır; X'in karşısındaki baz yeşildir, yani guanindir."],
"Göstergeye göre kırmızı adenin, mavi timin, yeşil guanin, sarı sitozindir. Üst zincirdeki renkler soldan sağa yeşil, mavi, sarı, kırmızı, kırmızı, yeşil, mavi, sarıdır; bu da G T C A A G T C dizilişini verir. X'in karşısında yeşil (guanin) bulunduğu için X yerine sitozin takılmalıdır.","P33")
# 34
def _yanlis_zincir(ax):
    for i,b in enumerate("ATGC"):
        x=i*1.4; ax.plot([x-.6,x+.8 if i<3 else x],[0,0],c=ESKI,lw=2.5,zorder=1)
        _fosfat(ax,x-.6,0,.15); _seker(ax,x,0,.24)
        ax.plot([x-.6,x-.6],[-.15,-.45],c="#333",lw=1.5); _baz(ax,x-.6,-.45,-1.25,b,fs=9)
    ax.text(2.1,.55,"Selin'in çizimi",ha="center",fontsize=10,weight="bold")
    _fosfat(ax,-.4,-1.75,.13); ax.text(-.15,-1.75,"Fosfat",va="center",fontsize=9); _seker(ax,1.6,-1.75,.18); ax.text(1.85,-1.75,"Şeker",va="center",fontsize=9)
    ax.add_patch(mp.Rectangle((3.25,-1.9),.3,.3,fc="#eee",ec="#333")); ax.text(3.65,-1.75,"Organik baz",va="center",fontsize=9)
    ax.set_xlim(-1.0,5.2); ax.set_ylim(-2.05,.85); ax.set_aspect("equal"); ax.axis("off")
CIZ["P34"]=(_yanlis_zincir,(4.4,2.1))
q("hata_bulma","görselli","orta",
"Selin, DNA'nın tek bir zincirini defterine çiziyor. Öğretmeni, zincirin kenarı doğru olsa da bazların bağlandığı yerde bir yanlışlık olduğunu söylüyor.\n\n**Selin'in çizimini düzeltmek için ne yapması gerekir?**",
["Bazları fosfatlara değil şekerlere bağlamalıdır.","Fosfatları zincirden çıkarmalıdır.","Bazları zincirin üst tarafına taşımalıdır.","Her nükleotide bir şeker daha eklemelidir."],
[None,"Fosfatlar zincirin kenarının yapısında yer alır; çıkarılırsa nükleotidler bağlanamaz.",
 "Bazların zincirin altında ya da üstünde çizilmesi yapıyı değiştirmez; sorun bağlandıkları parçadır.",
 "Bir nükleotidde yalnız bir şeker bulunur; şeker sayısını artırmak yanlıştır."],
"Bir nükleotidde fosfat ve organik baz şekere bağlıdır; şeker iki parçayı birleştiren merkezdir. Selin'in çiziminde zincirin kenarı fosfat ve şekerlerin sırayla bağlanmasıyla doğru kurulmuş, ancak bazlar fosfatlara bağlanmıştır. Her baz, ait olduğu nükleotidin şekerine bağlanacak biçimde yeniden çizilmelidir.","P34")
# 35
q("kavram_iliskisi","bağlam","kolay",
"DNA'nın açık adı \"deoksiribonükleik asit\"tir. Bu adın \"deoksiribo\" kısmı DNA'yı oluşturan nükleotidlerdeki bir yapının adından, \"nükleik\" kısmı ise bu maddenin ilk kez hücre çekirdeğinden elde edilmesinden gelir.\n\n**Adın \"deoksiribo\" kısmı nükleotidin hangi bileşenini anlatır?**",
["Şekeri","Fosfatı","Adenin bazını","Baz çiftini"],
[None,"Fosfat nükleotidin bir bileşenidir ama \"deoksiribo\" adı fosfattan gelmez.",
 "Adenin dört bazdan yalnızca biridir; bütün nükleotidlerde bulunmaz.",
 "Baz çifti iki nükleotidin bazlarından oluşur; tek bir nükleotidin bileşeni değildir."],
"DNA'daki her nükleotidde bulunan şekerin adı deoksiribozdur; \"deoksiribo\" bu şekerden gelir. Şeker bütün nükleotidlerde ortaktır, bu yüzden molekülün adı bu ortak bileşene göre verilmiştir. Bazlar dört çeşit olduğu için tek bir baz adı molekülün tamamını anlatamaz.")
# 36
CIZ["P36"]=dna("TGACCTA",gen=(4.4,2.4),numara=[("1","b",2,"u"),("2","b",4,"a")])
q("dy_dizisi","görselli","zor",
"Bir yayınevi, ders kitabına koyacağı DNA modeli için bir öğretmenden aşağıdaki ifadeleri değerlendirmesini istiyor:\n• 1 numaralı baz adenindir ve karşısında timin bulunur.\n• 2 numaralı baz guanindir.\n• Modeldeki her basamakta iki baz yer alır.\n• Modelin üst ve alt zincirlerindeki baz dizilişi aynıdır.\n\n**Öğretmenin ifadeleri sırasıyla doğru (D) ya da yanlış (Y) olarak işaretlediği sıralama hangisidir?**",
["D, D, D, Y","D, Y, D, Y","Y, D, D, Y","D, D, Y, D"],
[None,"2 numaralı baz alt zincirde, üstünde C bulunan konumdadır; C'nin karşısında G vardır, ifade doğrudur.",
 "1 numaralı baz üst zincirdeki A'dır ve karşısında T bulunur; ilk ifade doğrudur.",
 "Her basamakta iki baz vardır; zincirlerin dizilişi ise aynı değil tamamlayıcıdır."],
"1 numaralı baz üst zincirin üçüncü konumundaki A'dır ve karşısında T vardır (D). 2 numaralı baz alt zincirin beşinci konumundadır; üstünde C bulunduğu için bu baz G'dir (D). Modeldeki her basamak karşılıklı iki bazdan oluşur (D). Üst zincir TGACCTA, alt zincir ACTGGAT olduğundan dizilişler aynı değildir (Y).","P36")
# 37
q("neden_sonuc","bağlam","orta",
"Dermatologlar, güneş ışığının yoğun olduğu saatlerde uzun süre güneşte kalmamayı ve güneş kremi kullanmayı öneriyor. Güneşten gelen UV ışınları deri hücrelerinin DNA'sında hatalara yol açabiliyor.\n\n**Hücrelerde DNA onarım sistemi bulunduğu hâlde bu önerinin yapılmasının nedeni hangisidir?**",
["Hata sayısı arttıkça bazı hatalar onarılamadan kalabilir ve kalıcı değişikliklere yol açabilir.","Onarım sistemi yalnızca gece çalıştığı için gündüz oluşan hatalar onarılamaz.","UV ışınları onarım sistemini tamamen yok eder.","DNA'da oluşan hatalar hiçbir zaman onarılamaz."],
[None,"Metinde onarım sisteminin çalıştığı zamanla ilgili bir bilgi yoktur; bu bir uydurma gerekçedir.",
 "Onarım sistemi yok olmaz; ancak çok sayıda hata oluştuğunda hepsini düzeltemeyebilir.",
 "Hücreler DNA'daki hataların çoğunu onarabilir; \"hiçbir zaman\" ifadesi yanlıştır."],
"Hücrelerde DNA'daki hataları düzelten onarım sistemleri vardır ve hataların çoğu onarılır. Ancak uzun süre UV ışınına maruz kalındığında çok sayıda hata oluşur; bu hatalardan bazıları onarılamadan kalabilir ve DNA'da kalıcı değişikliklere (mutasyonlara) yol açabilir. Öneri, oluşan hata sayısını azaltarak bu riski düşürmeyi amaçlar.")
# 38
def _p38(ax):
    _lad(ax,0,0,"CGTAC",numara=[("1","f",1,"u"),("2","s",2,"u")])
    ax.add_patch(mp.FancyBboxPatch((3-.3,-.95),.6,1.9,boxstyle="round,pad=.03",fc="none",ec="#c62828",ls="--",lw=1.6,zorder=8)); _no(ax,3.5,0,"3")
    ax.plot([.55,.55],[-1.27,-1.8],c="#555",lw=.8); _no(ax,.55,-1.95,"4")
    ax.set_xlim(-.8,4.6); ax.set_ylim(-2.3,1.95); ax.set_aspect("equal"); ax.axis("off")
CIZ["P38"]=(_p38,(3.6,2.6))
q("olumsuz_kok","görselli","zor",
"Bir öğretmen, DNA modelinde dört yeri numaralandırıyor: 1 ve 4 bir fosfatı, 2 bir şekeri, 3 ise kesikli çerçeveyle gösterilen bir basamağı işaret ediyor.\n\n**Numaralı kısımlardan hangisi tek bir nükleotidin parçası olarak <u>gösterilemez</u>?**",
["3","1","2","4"],
[None,"1 numaralı fosfat, üst zincirdeki bir nükleotidin parçasıdır.",
 "2 numaralı şeker, üst zincirdeki bir nükleotidin merkezidir.",
 "4 numaralı fosfat, alt zincirdeki bir nükleotidin parçasıdır."],
"Bir nükleotid bir fosfat, bir şeker ve bir bazdan oluşur. 1 ve 4 numaralı fosfatlar ile 2 numaralı şeker birer nükleotidin parçasıdır. 3 numaralı çerçeve ise iki zincirden gelen ve karşılıklı eşleşen iki bazı, yani bir baz çiftini içine alır; bu yapı iki farklı nükleotide aittir. Bu nedenle 3 tek bir nükleotidin parçası olarak gösterilemez.","P38")
# 39
q("gorus_degerlendirme","bağlam","zor",
"Bir sağlık belgeselini izleyen öğrenciler DNA'daki hatalar hakkında konuşuyor.\nArzu: \"DNA'daki hataların çoğu hücredeki onarım sistemleriyle düzeltilir.\"\nTaylan: \"Onarılamayan bir hata, hücre bölündüğünde yeni hücrelere de aktarılabilir.\"\nÖykü: \"DNA'da bir hata oluştuğunda hücre o DNA'yı atıp yeni bir DNA üretir.\"\n\n**Hangi öğrencilerin görüşü bilimsel olarak doğrudur?**",
["Arzu ve Taylan","Yalnız Arzu","Taylan ve Öykü","Arzu, Taylan ve Öykü"],
[None,"Taylan da haklıdır; onarılamayan hata DNA'da kalır ve bölünmeyle yeni hücrelere geçebilir.",
 "Öykü yanılır; hücre DNA'sını atıp yenisini üretmez, hatalı kısmı onarmaya çalışır.",
 "Öykü'nün görüşü yanlıştır; hatalar onarım sistemleriyle düzeltilir ya da DNA'da kalır."],
"Hücrelerde DNA'daki hataların çoğunu düzelten onarım sistemleri vardır; Arzu haklıdır. Onarılamayan bir hata DNA'da kalır ve hücre bölünürken DNA eşlendiği için yeni hücrelere aktarılabilir; Taylan da haklıdır. Hücre, hatalı DNA'yı atıp yerine yenisini üretmez; Öykü'nün görüşü yanlıştır.")
# 40
def _onarim_adim(ax):
    P=[("K","bosluk"),("L","normal"),("M","dolu"),("N","hata")]
    for k,(et,t) in enumerate(P):
        x=(k%2)*3.1; y0=-(k//2)*3.0; ax.add_patch(mp.FancyBboxPatch((x,y0),2.8,2.4,boxstyle="round,pad=.04",fc="white",ec="#90a4ae"))
        u="GATC"; a=[ES[b] for b in u]
        if t=="hata": a[2]="C"
        if t=="bosluk": a[2]=" "
        _lad(ax,x+.45,y0+1.2,u,alt=a,s=.55,fs=9)
        if t=="hata": ax.add_patch(mp.Circle((x+.45+2*.55,y0+1.2),.55,fc="none",ec="#c62828",lw=1.6,ls="--",zorder=9))
        if t=="dolu": ax.add_patch(mp.Rectangle((x+.45+2*.55-.3,y0+1.2-.7),.55,.62,fc="none",ec="#2e7d32",lw=1.6,zorder=9))
        ax.text(x+1.4,y0-.3,et,ha="center",fontsize=11,weight="bold")
    ax.set_xlim(-.1,6.0); ax.set_ylim(-3.6,2.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P40"]=(_onarim_adim,(4.4,4.1))
q("surec_siralama","görselli","zor",
"Bir animasyon filmi, bir hücrenin DNA'sında oluşan hatanın onarılışını dört sahnede gösteriyor. Sahnelerin görüntüleri karışık sırayla kaydedilmiş.\n\n**Sahneler olayların oluş sırasına göre dizilirse hangi sıralama elde edilir?**",
["L – N – K – M","N – L – K – M","L – K – N – M","L – N – M – K"],
[None,"Hata ancak normal bir DNA'da oluşabilir; ilk sahne hatasız DNA'dır.",
 "Hatalı baz fark edilmeden çıkarılamaz; boşluk, hatadan sonra oluşur.",
 "Boşluk doldurulmadan önce hatalı baz çıkarılmalıdır; K, M'den önce gelir."],
"L'de bütün basamaklar doğru eşleşmiş, hatasız bir DNA vardır. N'de alt zincirde T'nin karşısına A yerine C gelmiş, çemberle gösterilen hata oluşmuştur. K'de hatalı baz çıkarılmış ve alt zincirde boşluk kalmıştır. M'de boşluk, karşısındaki T ile doğru eşleşen adeninle doldurulmuş ve DNA onarılmıştır.","P40")

# 41
q("varsayim","bağlam","kolay",
"DNA'da organik bazlar iki zincirin arasında, içeride yer alır ve karşılıklı eşleşir. Bir öğrenci, bazların zincirlerin dış yüzünde olduğu bir DNA hayal ediyor.\n\n**Bazlar zincirlerin dış yüzünde olsaydı aşağıdakilerden hangisi beklenirdi?**",
["Bazlar eşleşemez, iki zincir bazlarla bir arada tutulamazdı.","DNA'daki nükleotid çeşidi artardı.","Her nükleotidde iki şeker bulunurdu.","DNA'nın şeker-fosfat zincirleri ortadan kalkardı."],
[None,"Bazların yeri değişse de çeşitleri değişmez.",
 "Bazların yeri nükleotiddeki şeker sayısını değiştirmez.",
 "Şeker-fosfat zincirleri yine bulunurdu; yalnız bazlar içe değil dışa bakardı."],
"İki zincir, aralarında karşılıklı eşleşen bazlar sayesinde bir arada durur. Bazlar zincirlerin dış yüzünde olsaydı iki zincirin bazları birbirine uzanamaz ve eşleşemezdi; zincirleri birbirine tutturan basamaklar oluşmazdı. Diğer seçenekler bazların yeriyle ilgisi olmayan değişiklikler önerir.",kurgu="KG5")
# 42
CIZ["P42"]=tab(["Grup","İki zincir","Doğru baz\neşleşmesi","Şeker-fosfat\nkenarlar","Sarmal biçim"],
 [["1","✓","✗","✓","✓"],["2","✓","✓","✓","✗"],["3","✗","✗","✓","✓"],["4","✓","✓","✗","✗"]],gen=(5.6,2.3),sut=[.12,.2,.24,.24,.2])
q("veri_yorumlama","tablolu","orta",
"Öğretmen, DNA modeli yapan dört grubun çalışmalarını dört ölçüte göre değerlendirip sonuçları tabloya işliyor. Karşılanan ölçütler ✓, karşılanmayanlar ✗ ile gösteriliyor.\n\n**Değerlendirme tablosuna göre modelini yalnızca iki zincirini birbiri etrafında çevirerek tamamlayabilecek grup hangisidir?**",
["2","1","3","4"],
[None,"1. grubun modeli zaten sarmaldır; eksiği yanlış eşleştirilmiş bazlardır.",
 "3. grubun modeli tek zincirlidir ve bazları yanlış eşleşmiştir; çevirmek yetmez.",
 "4. grubun modelinde şeker-fosfat kenarlar da eksiktir; yalnız çevirmek yeterli olmaz."],
"Modeli yalnız çevirerek tamamlayabilmek için sarmal biçim dışındaki bütün ölçütlerin karşılanmış olması gerekir. Tabloda 2. grup iki zincir, doğru baz eşleşmesi ve şeker-fosfat kenarlar ölçütlerini karşılamış, yalnız sarmal biçimi eksik bırakmıştır. 4. grup da sarmal değildir ama şeker-fosfat kenarları eksik olduğu için ek düzeltme gerekir.","P42")
# 43
GEM["P43"]=("""Four panels side by side, each showing one craft material alone on a white table, clean illustration, same scale. Panel 1: a straight, stiff, thick wooden dowel rod about 50 cm long. Panel 2: a long, soft, bendable fuzzy pipe cleaner (chenille stem) about 50 cm long, shown gently curved. Panel 3: a single small rubber band forming a closed ring. Panel 4: a short stack of about ten metal coins. No hands, no text, no numbers.""",["1","2","3","4"])
q("karar_tercih","görselli","kolay",
"Okan, DNA modelinin iki kenarını yapmak için malzeme arıyor. Kenarların uzun olmasını ve model bitince birbiri etrafında kolayca çevrilip sarmal biçim alabilmesini istiyor.\n\n**Okan'ın kenarlar için seçmesi gereken malzeme hangisidir?**",
["2","1","3","4"],
[None,"Tahta çubuk uzundur ama sert olduğu için bükülemez; sarmal biçim verilemez.",
 "Lastik halka kapalı ve kısadır; uzun bir zincir kenarı oluşturamaz.",
 "Üst üste dizili madeni paralar uzun ve esnek bir kenar oluşturamaz."],
"DNA'nın iki kenarı uzun şeker-fosfat zincirleridir ve birbiri etrafında dönerek sarmal oluşturur. Bu yüzden kenarlar için hem uzun hem de kolayca bükülebilen bir malzeme gerekir. 2 numaralı tüylü tel bu iki özelliği birlikte taşır; 1 numaralı tahta çubuk uzun olsa da bükülemediği için sarmal biçim verilemez.","P43")
# 44
GEM["P44"]=("""One panel: four large jigsaw-puzzle-like plastic pieces on a white table, top view, clean illustration. Top row: a red piece with a triangular tab is fitted perfectly into a blue piece with a matching triangular notch; next to them a green piece with a round tab is fitted perfectly into a yellow piece with a matching round notch. Bottom row: a separate red piece (triangular tab) pushed against a yellow piece (round notch): they clearly do NOT fit, leaving a visible gap and overlap. No hands, no text, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Bir öğretmen, renkli yapboz parçalarıyla DNA'nın bir özelliğini modelliyor. Parçaların bazıları birbirine tam oturuyor, bazıları ise hiç oturmuyor.\n\n**Öğretmenin yapboz modeli DNA'nın hangi özelliğini anlatmaktadır?**",
["Her bazın karşı zincirde yalnız belirli bir bazla eşleşmesini","Nükleotidlerin şeker ve fosfat kısımlarıyla zincir oluşturmasını","DNA'nın paketlenerek kromozom oluşturmasını","İki zincirin birbiri etrafında dönerek sarmal oluşturmasını"],
[None,"Yapbozda zincir oluşumu değil, parçaların hangi parçayla eşleştiği gösterilmiştir.",
 "Modelde paketlenme ya da sarılma yoktur; yalnız eşleşme gösterilmiştir.",
 "Parçalar düz bir masada eşleştirilmiştir; modelde sarmal biçim yoktur."],
"Modelde kırmızı parça yalnız maviye, yeşil parça yalnız sarıya tam oturmaktadır; kırmızı ile sarı ise birbirine oturmaz. Bu durum DNA'da adeninin yalnız timinle, guaninin yalnız sitozinle eşleşmesine benzer. Diğer seçenekler DNA'nın doğru özellikleridir ama yapboz modeli bu özellikleri göstermez.","P44")
# 45
q("model_benzetme","bağlam","kolay",
"Francis Crick, 1953'te 12 yaşındaki oğluna yazdığı mektupta yeni kurdukları DNA modelini anlatır. Mektupta, bir zincirdeki bazların sırası verilirse öteki zincirin sırasının da yazılabileceğini belirtir. Bu mektubu okuyan Derin, anlatılan özelliği gösteren bir model yapmak istiyor.\n\n**Derin'in modelinde bu özelliğin görülebilmesi için hangisi yapılmalıdır?**",
["Her baz parçasını yalnız kendi eşine takılacak biçimde kesmek","Baz parçalarının hepsini aynı renge ve biçime getirmek","İki zinciri farklı sayıda baz parçasıyla kurmak","Baz parçalarını iki kenarın dış tarafına yapıştırmak"],
[None,"Parçaların aynı olmasını düzen sanır; bütün parçalar aynıysa karşı zincire hangi bazın geleceği bilinemez.",
 "Zincirlerin birbirinden bağımsız kurulabileceğini sanır; her bazın karşısında bir eşi bulunmalıdır.",
 "Bazların yerinin önemsiz olduğunu sanır; dışa yapıştırılan bazlar karşılıklı eşleşemez."],
"Mektupta anlatılan özellik iki zincirin birbirini tamamlamasıdır. Adenin yalnız timinle, guanin yalnız sitozinle eşleştiği için bir zincir ötekini belirler. Modelde her baz parçası yalnız kendi eşine takılabilirse bir zincir kurulduğunda karşısına gelecek parçalar da kesinleşir ve özellik görülür.",kurgu="KG12")
# 46
CIZ["P46"]=cift_kart([("ATGCCA","TACGGT"),("GGCATA","CCGTAT")],et=["Fasulye","Sincap"],gen=(4.6,1.7),fs=12)
q("karsilastirma","görselli","orta",
"Bir araştırmacı, fasulye bitkisinden ve sincaptan aldığı DNA'ların eşit uzunluktaki birer parçasını kartlara yazıyor. Kartlarda üst satır bir zinciri, alt satır karşı zinciri gösteriyor.\n\n**Kartlara göre iki DNA parçası için hangisi doğrudur?**",
["İkisinde de aynı eşleşme kuralı geçerlidir; baz dizilişleri farklıdır.","Fasulyenin DNA'sında sincapta bulunmayan bir baz çeşidi vardır.","Sincabın DNA parçası tek zincirlidir.","İki parçanın baz dizilişi aynı, eşleşme kuralları farklıdır."],
[None,"İki parçada da A, T, G ve C bazlarının hepsi bulunur.",
 "Sincap kartında da iki satır, yani iki zincir vardır.",
 "Dizilişler farklıdır; eşleşme kuralı ise iki canlıda da aynıdır."],
"İki kartta da üst ve alt satırlar konum konum A–T ve G–C kuralına göre eşleşmiştir; kural bitkide de hayvanda da aynıdır. Fasulyenin üst zinciri ATGCCA, sincabınki GGCATA'dır; iki canlının DNA'sını ayıran bazların diziliş sırasıdır. İki parçada da dört baz çeşidinin hepsi kullanılmıştır.","P46")
# 47
def _p47(ax):
    _sarmal(ax,0,0,L=8,A=.9,tur=2,n=16,dizi="ATTCGAGCTAGCATGC")
    for j,(b,ad) in enumerate((("A","Adenin"),("T","Timin"),("G","Guanin"),("C","Sitozin"))):
        ax.add_patch(mp.Rectangle((j*2.1,-1.75),.35,.28,fc=BR[b],ec="#333")); ax.text(j*2.1+.45,-1.61,ad,va="center",fontsize=9)
    ax.set_xlim(-.3,8.4); ax.set_ylim(-1.95,1.2); ax.set_aspect("equal"); ax.axis("off")
CIZ["P47"]=(_p47,(5.6,2.3))
q("oncullu","öncüllü","zor",
"Bir öğrencinin bilgisayarda çizdiği ikili sarmal modelinde bazlar renklerle gösterilmiş; renklerin anlamı çizimin altındaki göstergede verilmiş.\n\nI. Her basamak iki farklı renkten oluşur.\nII. Modelin iki kenarı birbirine paralel düz çizgilerdir.\nIII. Kırmızı renkli bazın karşısında her zaman mavi renkli baz bulunur.\n\n**Çizime göre yukarıdakilerden hangileri doğrudur?**",
ONC,["III de doğrudur; kırmızı (adenin) her basamakta mavi (timin) ile eşleşmiştir.","Kenarlar düz değil, birbiri etrafında kıvrılan sarmal çizgilerdir; II yanlıştır.",None,"Kenarlar sarmaldır; II yanlış olduğu için bu seçenek de yanlıştır."],
"Çizimdeki her basamak iki farklı renkten oluşur, çünkü iki farklı baz eşleşir (I). Göstergeye göre kırmızı adenini, mavi timini gösterir; kırmızının bulunduğu bütün basamaklarda karşı yarı mavidir (III). Modelin iki kenarı düz ve paralel değil, birbiri etrafında kıvrılarak sarmal oluşturan çizgilerdir; II yanlıştır.","P47",sira=True,dogru="I ve III")
# 48
q("bilimin_dogasi","bağlam","zor",
"Watson ve Crick'in 1953'te önerdiği ikili sarmal modeli bugün de kabul görmektedir. Ancak sonraki yıllarda yapılan çalışmalar, DNA'nın proteinlerle nasıl paketlendiği ve hatalarının nasıl onarıldığı gibi konularda modele yeni ayrıntılar eklemiştir.\n\n**Bu durum bilimsel modellerle ilgili aşağıdaki yargılardan hangisini destekler?**",
["Bilimsel modeller yeni kanıtlar elde edildikçe geliştirilebilir.","Bilimsel modeller bir kez önerildikten sonra hiç değişmez.","Yeni bilgiler eklenen bir model tamamen yanlış kabul edilir.","Bilimsel modeller yalnızca tek bir bilim insanının çalışmasıyla oluşur."],
[None,"Metinde modele sonradan yeni ayrıntılar eklendiği belirtilmiştir; model değişmez değildir.",
 "Model bugün de kabul görmektedir; yeni ayrıntılar modeli çürütmemiş, geliştirmiştir.",
 "Model iki bilim insanınca önerilmiş, sonraki pek çok çalışmayla ayrıntılandırılmıştır."],
"Metne göre ikili sarmal modelinin temel yapısı hâlâ geçerlidir, ancak yeni çalışmalar modele paketlenme ve onarım gibi konularda ayrıntılar eklemiştir. Bu, bilimsel modellerin yeni kanıtlarla geliştirilebildiğini gösterir. C seçeneği \"geliştirme\" ile \"çürütme\"yi karıştırır.")
# 49
q("karar_tercih","uzun şıklı","zor",
"Bir müze, ziyaretçilerin elleriyle açıp kapatabileceği büyük bir DNA modeli yaptıracak. Modelde iki zincir karşılıklı bazlarla birbirine tutunacak; ziyaretçiler hücre bölünmeden önce iki zincirin nasıl ayrıldığını da modelde deneyebilecek.\n\n**Karşılıklı bazları birbirine tutturmak için en uygun malzeme ve gerekçesi hangisidir?**",
["Küçük mıknatıslar; zincirleri bir arada tutar ama zincirlerin kırılmadan ayrılıp yeniden birleşmesine izin verir.",
 "Güçlü yapıştırıcı; DNA'nın iki zinciri hiçbir zaman ayrılmadığı için kalıcı bağlantı gerekir.",
 "Vida; zincirlerin hiçbir durumda birbirinden ayrılmaması gerekir.",
 "Hiçbir bağlantı kullanmamak; DNA'da karşılıklı bazlar arasında bağ yoktur."],
[None,"DNA'nın iki zinciri, örneğin hücre bölünmeden önce birbirinden ayrılabilir; kalıcı yapıştırma bunu gösteremez.",
 "Vida da kalıcı bir bağlantıdır; zincirlerin ayrılabilmesi modellenemez.",
 "Karşılıklı bazlar arasında bağlar vardır; bu bağlar zincirleri bir arada tutar."],
"DNA'da karşılıklı bazlar arasındaki bağlar iki zinciri bir arada tutar; ancak bu bağlar hücre bölünmeden önce zincirlerin birbirinden ayrılmasına izin verir. Mıknatıslar hem zincirleri birbirine tutturur hem de zincirlerin kırılmadan ayrılıp yeniden birleşmesini sağlar. Yapıştırıcı ve vida kalıcı olduğu için ayrılmayı, D seçeneği ise zincirlerin bir arada durmasını modelleyemez.")
# 50
q("model_benzetme","bağlam","kolay",
"Eski fotoğraf makinelerinde önce bir \"negatif\" film oluşur: fotoğrafta açık renkli olan yerler negatifte koyu, koyu renkli yerler açık görünür. Negatife bakan bir fotoğrafçı, fotoğrafın nasıl görüneceğini kesin olarak söyleyebilir.\n\n**Fotoğraf ile negatifi arasındaki ilişki, DNA'nın hangi özelliğine benzetilebilir?**",
["İki zincirin eşleşme kuralı nedeniyle birbirini tamamlamasına","İki zincirin birbirinin tamamen aynısı olmasına","Nükleotidlerin dört çeşit olmasına","DNA'nın hücre çekirdeğinde bulunmasına"],
[None,"Negatif fotoğrafın aynısı değil, tersidir; DNA zincirleri de özdeş değil tamamlayıcıdır.",
 "Benzetmede iki durum (açık-koyu) vardır; ilişki çeşit sayısını değil karşılığı anlatır.",
 "Benzetme bir yerden değil, iki yapı arasındaki karşılık ilişkisinden söz eder."],
"Fotoğraftaki her açık yerin negatifte koyu, her koyu yerin açık olması, iki görüntünün birbirinin karşılığı olduğunu gösterir. DNA'da da bir zincirde A olan yerde diğerinde T, G olan yerde C bulunur; bir zincir bilinince diğeri kesin olarak bulunabilir. B seçeneği tamamlayıcılığı özdeşlikle karıştırır.")

# ===================== OYSS =====================
# O1 — model tasarlatan
GEM["P51"]=("""One panel: candy-based craft materials on a classroom table, top view, clean illustration. Two long red licorice sticks; a bowl of small white marshmallows; a bowl of small purple gumdrops; a box of wooden toothpicks; four small bowls of gummy bears, one bowl per colour: red, green, yellow and orange (each bowl only one colour). A sheet of plain paper and a pencil. No people, no text, no numbers.""",[])
o("model_tasarimi","orta",
"Zehra, masadaki şekerleme malzemeleriyle DNA'nın yapısını gösteren bir model yapacak.",
[("Modelde fosfat, şeker ve dört çeşit bazı hangi malzemelerle göstereceğini yazınız.","Fosfat: mor şekerleme; şeker: beyaz marşmelov; bazlar: dört farklı renkteki ayıcık şekerler (ör. kırmızı adenin, yeşil timin, sarı guanin, turuncu sitozin). Meyankökü çubukları şeker-fosfat zincirinin kenarı olarak kullanılabilir.",2,
  "Üç bileşeni malzemelerle eşleştirip dört bazı dört farklı renkle göstermeyen cevap 1 puan."),
 ("Basamakları nasıl kuracağını, eşleşme kuralını da kullanarak açıklayınız.","Her kürdana iki ayıcık şeker takılır ve kürdanın iki ucu karşılıklı zincirlerdeki şekerlere (marşmelovlara) tutturulur. Adenini gösteren renk yalnız timini gösteren renkle, guanini gösteren renk yalnız sitozini gösteren renkle aynı kürdana takılır.",3,
  "Basamağın iki bazdan oluştuğunu ve şekerlere bağlandığını doğru anlatıp eşleşme kuralını renklerle göstermeyen cevap 2 puan; yalnız \"kürdanlara şeker takarım\" diyen cevap 1 puan."),
 ("Model bitince DNA'nın gerçek biçimine benzemesi için yapılması gereken işlemi yazınız.","İki kenar, basamaklar bozulmadan birbiri etrafında çevrilerek modele sarmal biçim verilmelidir.",2,
  "\"Çevirmek/bükmek\" deyip iki zincirin birbiri etrafında dönmesine ya da sarmal kavramına değinmeyen cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=dna("GCTAATGC",alt=list("CGAGTACT"),numara=[("1","b",3,"a"),("2","b",7,"a")],gen=(4.8,2.5))
o("hata_bulma","orta",
"Volkan'ın proje ödevi için hazırladığı DNA modelinin alt zincirinde bazı bazlar yanlış yerleştirilmiştir. Öğretmeni iki bazı numarayla işaretlemiştir.",
[("1 ve 2 numaralı bazların neden yanlış olduğunu açıklayınız.","1 numaralı baz G'dir ama karşısında A vardır; adenin yalnız timinle eşleşir. 2 numaralı baz T'dir ama karşısında C vardır; sitozin yalnız guaninle eşleşir.",2,
  "İki bazdan yalnız birinin yanlışlığını doğru gerekçeyle açıklayan cevap 1 puan."),
 ("Modelin alt zincirini soldan sağa doğru biçimde yazınız.","C G A T T A C G",2,
  "Sekiz bazdan en çok biri hatalı olan cevap 1 puan."),
 ("Alt zincirin doğru yazılabilmesini sağlayan DNA özelliğini açıklayınız.","DNA'nın iki zinciri birbirini tamamlar; bir zincirde A varsa karşısında T, G varsa karşısında C bulunur. Bu nedenle bir zincir bilinirse diğeri kesin olarak yazılabilir.",2,
  "Eşleşme kuralını yazıp zincirlerin tamamlayıcı olduğu sonucuna bağlamayan cevap 1 puan.")],"P52")
# O3
def _iki_cizim(ax):
    _lad(ax,0,0,"ATGCA",s=.55,fs=7.5); ax.text(1.1,-1.35,"1. çizim",ha="center",fontsize=10,weight="bold")
    _sarmal(ax,4.0,0,L=4.2,A=.7,tur=1.5,n=10,dizi="ATGCATTGCA",lw=2.2); ax.text(6.1,-1.35,"2. çizim",ha="center",fontsize=10,weight="bold")
    ax.set_xlim(-.6,8.5); ax.set_ylim(-1.6,1.2); ax.set_aspect("equal"); ax.axis("off")
CIZ["P53"]=(_iki_cizim,(5.6,2.0))
o("karsilastirma","kolay",
"Bir ders kitabında DNA'nın yapısını gösteren iki farklı çizim yan yana verilmiştir.",
[("İki çizimin DNA'nın yapısıyla ilgili ortak olarak gösterdiği iki özelliği yazınız.","İkisi de DNA'nın iki zincirden oluştuğunu ve iki zincirin karşılıklı eşleşen baz çiftleriyle (basamaklarla) birbirine bağlandığını gösterir.",2,
  "Ortak özelliklerden yalnız birini yazan cevap 1 puan."),
 ("Hangi çizimin DNA'nın gerçek biçimine daha yakın olduğunu gerekçesiyle yazınız.","2. çizim; DNA'nın iki zinciri düz değil, birbiri etrafında dönerek sarmal oluşturur.",2,
  "2. çizimi seçip sarmal yapıyı gerekçe olarak göstermeyen cevap 1 puan."),
 ("1. çizimin derste hâlâ kullanılmasının bir yararını yazınız.","Düz çizimde fosfat, şeker ve bazlar ile baz eşleşmeleri tek tek ve daha kolay görülür; parçaların adlandırılması kolaylaşır.",2,
  "\"Daha kolay\" deyip neyin daha kolay görüldüğünü belirtmeyen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=tab(["Grup","Maya hücresi","UV ışığı","Bir gün sonra yaşayan\nhücre oranı (%)"],
 [["1","Onarım sistemi çalışıyor","Yok","98"],["2","Onarım sistemi çalışıyor","20 dakika","85"],["3","Onarım sistemi bozuk","Yok","97"],["4","Onarım sistemi bozuk","20 dakika","30"]],gen=(6,2.3),sut=[.1,.4,.17,.33])
o("deney_yorumlama","zor",
"Bir araştırma grubu, iki tür maya hücresini UV ışığına maruz bırakıp ya da bırakmayıp bir gün sonra yaşayan hücrelerin oranını ölçmüştür.",
[("1 ve 3. grupların sonuçlarının birbirine yakın olmasının nedenini açıklayınız.","İki grup da UV ışığına maruz kalmamıştır; DNA'da UV kaynaklı hata oluşmadığı için onarım sisteminin bozuk olması yaşamayı belirgin biçimde etkilememiştir.",2,
  "UV verilmediğini söyleyip bunun hata oluşmaması ile ilişkisini kurmayan cevap 1 puan."),
 ("2 ve 4. grupları karşılaştırarak onarım sistemi hakkında ulaşılan sonucu yazınız.","Aynı UV ışığına maruz kalan hücrelerden onarım sistemi bozuk olanların çok daha azı yaşamıştır (%30'a karşı %85). Bu, onarım sisteminin UV ışığının DNA'da oluşturduğu hataları düzelterek hücrelerin yaşamasına katkı verdiğini gösterir.",3,
  "Verileri doğru karşılaştırıp sonucu onarım sisteminin DNA hatalarını düzeltmesine bağlamayan cevap 2 puan; yalnız \"4. grupta daha az hücre yaşamış\" diyen cevap 1 puan."),
 ("2. grupta da yaşayan hücre oranının %100 olmamasını açıklayınız.","Onarım sistemi çalışsa da UV ışığının oluşturduğu hataların hepsini onaramaz; onarılamayan hatalar bazı hücrelerin ölümüne yol açmıştır.",2,
  "Bazı hataların onarılamadığını söyleyip hücre ölümüyle ilişkilendirmeyen cevap 1 puan.")],"P54")
# O5 — deney tasarlatan
GEM["P55"]=("""One panel: laboratory materials neatly arranged on a white bench, clean textbook illustration, seen from slightly above. Six identical round transparent petri dishes, each with a thin cream-coloured layer of yeast growing on agar; a small desk lamp with a purple-glowing UV tube; a tube of sunscreen lotion; a roll of transparent plastic food film; a small timer; a pair of protective sunglasses. No people, no text, no labels, no numbers.""",[])
o("deney_tasarimi","zor",
"Doruk, \"Güneş kremi, UV ışığının canlı hücrelerin DNA'sında oluşturduğu zararı azaltır.\" hipotezini masadaki malzemelerle sınamak istiyor. Zararı, ışıktan bir gün sonra yaşayan maya hücresi miktarıyla ölçecek.",
[("Deneyin bağımsız, bağımlı ve iki kontrol değişkenini yazınız.","Bağımsız: kabın üstündeki filme güneş kremi sürülüp sürülmemesi. Bağımlı: bir gün sonra yaşayan maya miktarı. Kontrol: UV lambasının uzaklığı ve açık kalma süresi, maya türü ve miktarı, sıcaklık.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp tek kontrol değişkeni veren cevap 2 puan; değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) Kapların hepsini aynı şeffaf filmle örtmek. 2) Üç kabın filmine eşit miktarda güneş kremi sürmek, üçünü kremsiz bırakmak. 3) Gözlük takarak bütün kapları aynı uzaklıktan aynı süre UV lambasıyla aydınlatmak. 4) Kapları aynı ortamda bir gün bekletip yaşayan maya miktarını karşılaştırmak.",3,
  "Kremli ve kremsiz grupları kurup UV uygulayan ama aynı süre/uzaklık koşulunu belirtmeyen cevap 2 puan; yalnız \"kreme sürüp ışık tutarım\" düzeyinde kalan cevap 1 puan."),
 ("Hipotezi destekleyecek deney sonucunu yazınız.","Kremli kaplarda bir gün sonra yaşayan maya miktarı kremsiz kaplardakinden fazla olmalıdır.",1,
  "Bu maddede kısmi puan yoktur.")],"P55")
# O6
o("bilimin_dogasi","orta",
"Watson ve Crick, DNA'nın ikili sarmal modelini kurarken Rosalind Franklin'in X ışını fotoğraflarından ve Erwin Chargaff'ın baz miktarlarıyla ilgili bulgularından yararlanmıştır. Model 1953'te yayımlanmıştır.",
[("Bu örnek, bilimsel bilginin nasıl oluştuğu hakkında ne gösterir? Açıklayınız.","Bilimsel bilgi farklı bilim insanlarının çalışmalarının birleştirilmesiyle, iş birliği ve birikimle oluşur; tek bir kişinin tek bir deneyiyle ortaya çıkmaz.",2,
  "\"İş birliği\" ya da \"birikim\" fikrinden yalnız birini açıklamasız yazan cevap 1 puan."),
 ("Franklin'in fotoğrafının modelin hangi özelliğine kanıt oluşturduğunu yazınız.","DNA'nın sarmal (helezon) yapıda olduğuna.",2,
  "Bu maddede kısmi puan yoktur."),
 ("Modeldeki A–T ve G–C eşleşmesinin, Chargaff'ın hangi bulgusunu nasıl açıkladığını yazınız.","Chargaff, DNA'da adenin miktarının timine, guanin miktarının sitozine eşit olduğunu bulmuştur; bazların bu çiftler hâlinde eşleşmesi bu eşitliği açıklar.",2,
  "Eşitliği doğru yazıp eşleşmeyle ilişkilendirmeyen cevap 1 puan.")])
# O7
GEM["P56"]=("""One panel: an elegant spiral staircase inside a lighthouse tower, viewed from the side as a clean illustration with the outer wall cut away so the whole staircase is visible. Two continuous curved handrails wind around each other upward in a regular spiral, and evenly spaced flat steps connect the two handrails like rungs. No people, no text, no numbers.""",[])
o("model_benzetme","kolay",
"Bir mimar, bir deniz fenerindeki döner merdiveni inceleyen öğrencilere bu merdivenin DNA'ya benzediğini söylüyor.",
[("Merdivenin korkuluklarının ve basamaklarının DNA'nın hangi yapılarına benzediğini yazınız.","Korkuluklar şeker ve fosfatlardan oluşan iki zincire, basamaklar ise karşılıklı eşleşen baz çiftlerine benzer.",2,
  "Yalnız birini doğru eşleştiren cevap 1 puan."),
 ("Merdivenin DNA'nın hangi biçimsel özelliğini gösterdiğini yazınız.","İki zincirin birbiri etrafında dönerek oluşturduğu ikili sarmal yapıyı gösterir.",2,
  "\"Döner\" deyip iki zincirin birbiri etrafında dolandığını belirtmeyen cevap 1 puan."),
 ("Bu benzetmenin DNA'yı açıklamakta yetersiz kaldığı bir yönü yazınız.","Merdivenin bütün basamakları aynıdır ve tek parçadır; DNA'da her basamak iki bazdan oluşur ve bazlar dört çeşittir, yalnız belirli bazlar eşleşir.",2,
  "Yetersizliği belirtip DNA'daki doğru durumu açıklamayan cevap 1 puan.")],"P56")
# O8
def _tek_zincir(ax):
    u="TAGGCAT"; _lad(ax,0,0,u,alt=None)
    for i in range(len(u)):
        x=i; yy=-1.15; _fosfat(ax,x-.45,yy,.12); _seker(ax,x,yy,.2)
        ax.add_patch(mp.Rectangle((x-.19,yy+.2),.38,.91,fc="white",ec="#333",ls="--",lw=1.1,zorder=3))
    ax.plot([-.45,6],[-1.15,-1.15],c=ESKI,lw=2.8,zorder=1)
    ax.text(-.8,1.15,"Okunan zincir",ha="right",va="center",fontsize=9,weight="bold"); ax.text(-.8,-1.15,"Karşı zincir",ha="right",va="center",fontsize=9,weight="bold")
    ax.set_xlim(-2.9,6.6); ax.set_ylim(-1.6,1.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P57"]=(_tek_zincir,(5.4,2.0))
o("kural_uygulama","kolay",
"Bir laboratuvarda bir DNA parçasının yalnız bir zinciri okunabilmiş; karşı zincirin bazları boş bırakılmıştır.",
[("Karşı zincirin bazlarını soldan sağa sırasıyla yazınız.","A T C C G T A",2,
  "Yedi bazdan en çok biri hatalı olan cevap 1 puan."),
 ("Karşı zincir için yazılabilecek tek bir doğru dizi olmasının nedenini açıklayınız.","Her baz yalnız belirli bir bazla eşleşir (A–T, G–C); bu nedenle okunan zincirdeki her bazın karşısına gelecek baz kesindir.",2,
  "Eşleşme kuralını yazıp \"tek doğru dizi\" sonucuna bağlamayan cevap 1 puan."),
 ("Karşı zincirde, okunan zincirde bulunmayan bir baz çeşidi bulunabilir mi? Gerekçesiyle yazınız.","Hayır; okunan zincirde A, T, G ve C'nin hepsi vardır, karşı zincirde de bu dört bazın eşleri yani yine aynı dört baz bulunur. DNA'da başka baz çeşidi yoktur.",2,
  "\"Hayır\" deyip DNA'da yalnız dört çeşit baz bulunduğu gerekçesini vermeyen cevap 1 puan.")],"P57")
# O9
def _hatali_sarmal(ax):
    d="AGCTTAGCGATC"; L=8; n=len(d); A=.85; ph=2*np.pi*2/L
    x=np.linspace(0,L,400)
    for k in range(n):
        xx=(k+.5)*L/n; a=A*np.sin(ph*xx); c1=BR[d[k]]; c2=BR[ES[d[k]]] if k not in (3,7) else c1
        ax.plot([xx,xx],[a,0],c=c1,lw=5,solid_capstyle="butt"); ax.plot([xx,xx],[0,-a],c=c2,lw=5,solid_capstyle="butt")
        ax.text(xx,-1.3,str(k+1),ha="center",fontsize=9)
    ax.plot(x,A*np.sin(ph*x),c="#5d4037",lw=3,zorder=3); ax.plot(x,-A*np.sin(ph*x),c="#8d6e63",lw=3,zorder=1)
    for j,(b,ad) in enumerate((("A","Adenin"),("T","Timin"),("G","Guanin"),("C","Sitozin"))):
        ax.add_patch(mp.Rectangle((j*2.1,-1.95),.35,.28,fc=BR[b],ec="#333")); ax.text(j*2.1+.45,-1.81,ad,va="center",fontsize=9)
    ax.text(-.2,-1.3,"Basamak:",ha="right",fontsize=9)
    ax.set_xlim(-1.4,8.3); ax.set_ylim(-2.15,1.1); ax.set_aspect("equal"); ax.axis("off")
CIZ["P58"]=(_hatali_sarmal,(5.6,2.3))
o("hata_bulma","zor",
"Melek'in bilgisayarda çizdiği ikili sarmal modelinde bazlar renklerle gösterilmiştir. Basamaklar soldan sağa numaralandırılmıştır.",
[("Modelde yanlış eşleşmiş basamakların numaralarını yazınız.","4 ve 8 numaralı basamaklar.",2,
  "Yalnız birini doğru bulan ya da iki doğru basamağın yanında yanlış bir basamak da yazan cevap 1 puan."),
 ("Bu basamakların neden yanlış olduğunu ve nasıl düzeltilmesi gerektiğini açıklayınız.","4. basamakta iki yarı da mavi (timin–timin), 8. basamakta iki yarı da sarı (sitozin–sitozin) gösterilmiştir. Timinin karşısına adenin (kırmızı), sitozinin karşısına guanin (yeşil) çizilmelidir.",3,
  "İki basamaktan birini gerekçesi ve düzeltmesiyle, diğerini eksik açıklayan cevap 2 puan; yalnız \"aynı renkler eşleşmiş\" diyen cevap 1 puan."),
 ("Modelin doğru gösterdiği iki yapısal özelliği yazınız.","İki zincirin birbiri etrafında dönerek sarmal oluşturması; bazların iki zincirin arasında yer alması; diğer basamaklarda A–T ve G–C eşleşmeleri.",2,
  "Yalnız bir özellik yazan cevap 1 puan.")],"P58")
# O10
def _onarim_sonuc(ax):
    _lad(ax,0,1.2,"CTA",alt=list("GGT"),s=.6,fs=8); ax.add_patch(mp.Circle((.6,1.2),.5,fc="none",ec="#c62828",lw=1.6,ls="--",zorder=9))
    ax.text(.6,-.2,"Hatalı DNA",ha="center",fontsize=9.5,weight="bold")
    _ok(ax,(2.0,1.6),(3.2,2.3)); _ok(ax,(2.0,.8),(3.2,.1))
    ax.text(2.4,2.35,"onarılırsa",fontsize=9,style="italic",ha="center"); ax.text(2.4,-.05,"onarılmazsa,\nhücre bölünür",fontsize=9,style="italic",ha="center",va="top")
    _lad(ax,3.8,2.5,"CTA",s=.6,fs=8)
    _lad(ax,3.8,.2,"CTA",s=.6,fs=8); _lad(ax,6.4,.2,"CCA",s=.6,fs=8)
    ax.text(5.0,3.5,"1. durum: onarılmış DNA",ha="center",fontsize=9.5,weight="bold"); ax.text(5.0,-.95,"2. durum: iki yeni DNA",ha="center",fontsize=9.5,weight="bold")
    ax.text(3.35,.2,"K",ha="center",va="center",fontsize=11,weight="bold"); ax.text(5.95,.2,"L",ha="center",va="center",fontsize=11,weight="bold")
    ax.set_xlim(-.6,8.2); ax.set_ylim(-1.25,3.7); ax.set_aspect("equal"); ax.axis("off")
CIZ["P59"]=(_onarim_sonuc,(5.4,3.1))
o("neden_sonuc","zor",
"Bir hücrenin DNA'sında, çemberle gösterilen basamakta bir hata oluşmuştur. Şemada hatanın onarılması ve onarılmadan hücrenin bölünmesi durumları gösterilmiştir.",
[("Hatalı DNA'daki hatayı eşleşme kuralına göre açıklayınız.","Çemberle gösterilen basamakta üst zincirde T (timin), alt zincirde G (guanin) vardır; timin guaninle değil adeninle eşleşir.",2,
  "Hatalı basamağı doğru gösterip hangi bazın eşleşmesi gerektiğini yazmayan cevap 1 puan."),
 ("Hata onarılmadan hücre bölündüğünde oluşan K ve L DNA'larını karşılaştırınız.","K'de basamak T–A olarak doğru, yani ilk DNA'nın normal hâliyle aynıdır. L'de ise bu konum C–G olmuştur; L'nin dizilişi değişmiştir.",3,
  "K ile L'nin farkını doğru gösterip K'nin normal DNA ile aynı olduğunu belirtmeyen cevap 2 puan; yalnız \"L farklıdır\" diyen cevap 1 puan."),
 ("Onarımın hücre bölünmesinden önce yapılmasının önemini açıklayınız.","Hata bölünmeden önce onarılırsa yeni hücrelerin hepsi doğru DNA'yı alır. Onarılmazsa hata yeni hücrelerden birinde kalıcı bir değişikliğe (mutasyona) dönüşür ve sonraki bölünmelerle aktarılır.",2,
  "Kalıcı değişikliğe dönüşmeyi yazıp yeni hücrelere aktarımı belirtmeyen cevap 1 puan.")],"P59")
# O11
CIZ["P60"]=tab(["Model","Zincir sayısı","Bazların yeri","Biçim"],[["Pauling (1953 başı)","3","Dışta","Sarmal"],["Watson ve Crick (1953)","2","İçte, eşleşmiş","Sarmal"],["Bir öğrencinin önerisi","2","İçte, eşleşmiş","Düz merdiven"]],gen=(5.8,2.1),sut=[.34,.2,.26,.2])
o("bilimin_dogasi","zor",
"Linus Pauling da 1953'ün başında DNA için bir model önermişti. Tabloda Pauling'in modeli, Watson ve Crick'in modeli ve bir öğrencinin önerisi karşılaştırılmıştır. Franklin'in X ışını fotoğrafı DNA'nın sarmal olduğunu, Chargaff'ın bulguları ise A ile T'nin, G ile C'nin eşit miktarda bulunduğunu göstermiştir.",
[("Öğrencinin önerisi hangi bulguyla çelişir? Açıklayınız.","Franklin'in fotoğrafıyla çelişir; fotoğraf DNA'nın sarmal olduğunu gösterir, öğrencinin modeli ise düzdür.",2,
  "Çelişen bulguyu adlandırıp nedenini açıklamayan cevap 1 puan."),
 ("Watson ve Crick'in modelinin Chargaff'ın bulgularını Pauling'in modelinden daha iyi açıklamasının nedenini yazınız.","Watson ve Crick modelinde bazlar içte A–T ve G–C çiftleri hâlinde eşleşir; her A'nın bir T'si, her G'nin bir C'si olduğundan miktarlar eşit olur. Pauling'in modelinde bazlar dışta ve eşleşmemiştir; bu eşitliği açıklamaz.",3,
  "Watson-Crick modelindeki eşleşmeyi eşitliğe bağlayıp Pauling modelinin neden açıklayamadığını belirtmeyen cevap 2 puan; yalnız \"bazlar eşleşmiştir\" diyen cevap 1 puan."),
 ("Bu karşılaştırmadan, bilimsel bir modelin nasıl seçildiği hakkında çıkan sonucu yazınız.","Bilim insanları, eldeki kanıtların hepsini en iyi açıklayan modeli kabul eder; kanıtlarla çelişen modeller terk edilir ya da değiştirilir.",2,
  "\"Kanıta uyan model seçilir\" deyip çelişen modellerin değiştirildiğine/terk edildiğine değinmeyen cevap 1 puan.")],"P60")
# O12
def _hata_bar(ax):
    k=["Gölgede\n1 saat","Güneşte\n1 saat","Güneşte\n3 saat"]; ol=[10,120,400]; on=[10,118,385]
    x=np.arange(3); ax.bar(x-.18,ol,.36,color="#ffb74d",ec="#222",label="Oluşan hata"); ax.bar(x+.18,on,.36,color="#4db6ac",ec="#222",label="Onarılan hata")
    for i in range(3): ax.text(i-.18,ol[i]+8,str(ol[i]),ha="center",fontsize=9); ax.text(i+.18,on[i]+8,str(on[i]),ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(k,fontsize=9); ax.set_ylabel("Hata sayısı\n(100 deri hücresinde)",fontsize=9.5); ax.set_ylim(0,460); ax.legend(fontsize=8.6); ax.spines[["top","right"]].set_visible(False)
CIZ["P61"]=(_hata_bar,(5.4,3.0))
o("veri_yorumlama","orta",
"Bir araştırmada, laboratuvarda yetiştirilen deri hücreleri farklı koşullarda tutulmuş; DNA'da oluşan ve bir gün içinde onarılan hata sayıları belirlenmiştir.",
[("Her koşulda onarılamadan kalan hata sayısını grafikten bulunuz.","Gölgede 1 saat: 0; güneşte 1 saat: 2; güneşte 3 saat: 15.",2,
  "Üç değerden ikisini doğru bulan cevap 1 puan."),
 ("Grafiğe göre güneşte kalma süresi ile onarılamayan hata sayısı arasındaki ilişkiyi açıklayınız.","Güneşte kalma süresi arttıkça oluşan hata sayısı artar; onarım sistemi hataların çoğunu düzeltse de onarılamadan kalan hata sayısı da artar.",3,
  "İlişkinin yönünü doğru verip onarım sisteminin hataların çoğunu düzelttiğine değinmeyen cevap 2 puan; yalnız \"güneş zararlıdır\" diyen cevap 1 puan."),
 ("Onarılamayan hataların hücre için neden önemli olduğunu yazınız.","Onarılamayan hatalar DNA'da kalıcı değişikliklere (mutasyonlara) yol açabilir ve hücre bölündüğünde yeni hücrelere aktarılır.",2,
  "Kalıcı değişiklik ya da aktarım fikirlerinden yalnız birini yazan cevap 1 puan.")],"P61")
# O13 — çözüm tasarlatan
o("model_tasarimi","orta",
"Sınıf, DNA'daki bir hatanın onarılmasını küçük çocuklara anlatan kısa bir canlandırma (drama) hazırlayacak. Her öğrenci bir nükleotidi canlandıracak; öğrenciler tişörtlerindeki harflerle (A, T, G, C) bazlarını gösterecek.",
[("Canlandırmada iki zinciri ve baz eşleşmesini nasıl göstereceğinizi açıklayınız.","Öğrenciler karşılıklı iki sıra hâlinde durur; her sıra bir zinciri gösterir. Yan yana duranlar el ele tutuşarak zinciri oluşturur. Karşılıklı duranlardan A tişörtlü olan yalnız T tişörtlüyle, G tişörtlü olan yalnız C tişörtlüyle karşı karşıya gelir.",3,
  "İki sırayı ve eşleşme kuralını gösterip zincirdeki bağlantıyı (el ele tutuşma vb.) belirtmeyen cevap 2 puan; yalnız iki sıra oluşturmayı söyleyen cevap 1 puan."),
 ("Hatanın oluşmasını ve onarılmasını canlandırmada nasıl göstereceğinizi adım adım yazınız.","1) Bir öğrenci yanlış tişörtle (ör. A'nın karşısına C) sıraya girer. 2) \"Onarım ekibi\" rolündeki öğrenci yanlış eşleşmeyi fark eder. 3) Yanlış öğrenci sıradan çıkarılır. 4) Yerine doğru harfli (T) öğrenci girer ve eşleşme tamamlanır.",3,
  "Hatanın oluşması, fark edilmesi, çıkarılması ve doğrusunun yerleştirilmesi adımlarından üçünü doğru sırayla yazan cevap 2 puan; yalnız birini yazan cevap 1 puan."),
 ("Canlandırmanın sonunda izleyicilere verilecek tek cümlelik bilimsel mesajı yazınız.","Hücreler DNA'daki hataların çoğunu onarır; onarılamayan hatalar kalıcı değişikliklere yol açabilir.",1,
  "Bu maddede kısmi puan yoktur.")])
# O14
o("varsayim","orta",
"DNA'da şeker ve fosfatlar zincirin kenarlarını, bazlar ise basamakları oluşturur. Basamaklarda iki baz karşılıklı eşleşir.",
[("DNA tek zincirli olsaydı oluşan bir hatanın onarılmasının nasıl etkileneceğini nedeniyle açıklayınız.","Çift zincirli DNA'da hatalı bazın karşısındaki zincir doğru bazın ne olması gerektiğini gösterir. Tek zincirde böyle bir karşılık olmadığı için hangi bazın doğru olduğu bilinemezdi.",3,
  "Karşı zincirin kalıp/rehber işlevini belirtip tek zincirde bu bilginin olmayacağını açıklamayan cevap 2 puan; yalnız \"karşı zincir yoktur\" diyen cevap 1 puan."),
 ("Adenin ve guanin büyük, timin ve sitozin küçük bazlardır. Bazlar rastgele eşleşseydi DNA'nın görünümünde oluşacak değişikliği yazınız.","Basamakların uzunlukları farklı olurdu; zincirler arasındaki uzaklık yer yer değişir, düzgün bir merdiven ya da sarmal görünüm oluşmazdı.",2,
  "Basamakların düzensizleşeceğini söyleyip zincirler arası uzaklık/biçim bozulmasına değinmeyen cevap 1 puan.")])
# O15
o("kavram_iliskisi","kolay",
"Bir öğrenci, DNA'nın yapısıyla ilgili şu kavramları not defterine yazmıştır: fosfat, şeker, organik baz, nükleotid, zincir, baz çifti, ikili sarmal.",
[("Bu kavramları en küçük yapıdan en büyüğe doğru ilişkilendiren iki cümle yazınız.","Fosfat, şeker ve bir organik baz birleşerek nükleotidi oluşturur. Nükleotidler art arda bağlanarak zinciri, iki zincir karşılıklı bazlarla (baz çiftleriyle) birleşip birbiri etrafında dönerek ikili sarmalı oluşturur.",3,
  "Nükleotidin bileşenlerini ve zincir oluşumunu doğru yazıp baz çiftleri/ikili sarmal ilişkisini eksik bırakan cevap 2 puan; yalnız nükleotidin bileşenlerini yazan cevap 1 puan."),
 ("\"Baz çifti\" ile \"nükleotid\" arasındaki farkı açıklayınız.","Nükleotid fosfat, şeker ve bir bazdan oluşan tek birimdir. Baz çifti ise iki farklı zincirdeki iki nükleotidin karşılıklı eşleşen bazlarından oluşur.",2,
  "Tanımlardan yalnız birini doğru veren cevap 1 puan.")])
