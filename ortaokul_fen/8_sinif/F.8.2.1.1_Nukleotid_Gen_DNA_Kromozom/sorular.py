KOD="F.8.2.1.1"; AD="Nükleotid, gen, DNA ve kromozom kavramlarını açıklayarak bu kavramlar arasında ilişki kurar."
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
def zoom(paneller,gen=(6.2,2.1),no=True,et=None):
    """paneller: 'hucre','cekirdek','kromozom','dna','gen','nukleotid' sırası; altına 1,2,3... numaraları."""
    def f(ax):
        n=len(paneller); W=2.4
        for i,p in enumerate(paneller):
            x=i*W; ax.add_patch(mp.FancyBboxPatch((x,0),2,2,boxstyle="round,pad=.04",fc="white",ec="#90a4ae",lw=1.2))
            cx,cy=x+1,1
            if p=="hucre": _hucre(ax,cx,cy,.8,krom="ip")
            elif p=="cekirdek":
                ax.add_patch(mp.Circle((cx,cy),.85,fc="#d1c4e9",ec="#4527a0",lw=1.4))
                for (a,b,r) in ((-.35,.3,20),(.3,.35,-25),(-.25,-.35,40),(.35,-.3,0),(0,0,70)): _krom(ax,cx+a,cy+b,h=.42,w=.09,fc="#5e35b1",ec="#311b92")
            elif p=="kromozom": _krom(ax,cx,cy,h=1.6,w=.3,fc="#7e57c2",ec="#311b92")
            elif p in("dna","gen"):
                _lad(ax,x+.35,cy,"ATGCAG",s=.3,harf=False)
                if p=="gen": ax.add_patch(mp.Rectangle((x+.6,cy-.5),.75,1.0,fc="none",ec="#c62828",lw=2,ls="--",zorder=9))
            elif p=="nukleotid": _nuk_buyuk(ax,cx-.2,cy,"",s=.55)
            if i<n-1: _ok(ax,(x+2.05,1),(x+2.35,1))
            if no: _no(ax,cx,-.3,str(i+1))
            if et: ax.text(cx,-.3,et[i],ha="center",va="center",fontsize=9.5,weight="bold")
        ax.set_xlim(-.1,n*W-.3); ax.set_ylim(-.65,2.15); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def nuk_parca(gen=(4.2,1.9)):
    def f(ax):
        _nuk_buyuk(ax,0,0,"G",s=1.0)
        for et,x,y in (("1",-.9,0),("2",0,0),("3",1.0,0)):
            ax.plot([x,x],[y-.35 if et!="3" else y-.32,-.85],c="#555",lw=.8); _no(ax,x,-1.0,et)
        ax.set_xlim(-1.5,1.8); ax.set_ylim(-1.35,.65); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def bolunme_hucre(gen=(5.6,2.4)):
    def f(ax):
        _hucre(ax,1.2,1,1.05,krom="ip"); _hucre(ax,4.2,1,1.05,cekirdek=False)
        ax.add_patch(mp.Ellipse((4.2,1),1.4,1.0,fc="none",ec="#b39ddb",ls=":",lw=1))
        for (a,b) in ((-.4,.25),(-.1,.3),(.25,.2),(.45,-.15),(-.3,-.25),(0,-.2)): _krom(ax,4.2+a,1+b,h=.34,w=.08,fc="#5e35b1",ec="#311b92")
        ax.text(1.2,-.15,"K hücresi",ha="center",fontsize=10,weight="bold"); ax.text(4.2,-.15,"L hücresi",ha="center",fontsize=10,weight="bold")
        ax.set_xlim(-.1,5.5); ax.set_ylim(-.45,2.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def kromozom_sayilari(cift=False):
    pass


# ===================== TEST =====================
# 1
CIZ["P01"]=zoom(["hucre","cekirdek","kromozom","dna","nukleotid"])
q("kavram_iliskisi","görselli","kolay",
"Defne, kalıtsal yapıları anlatan bir afiş hazırlıyor. Afişte bir hücreden başlayıp her kutuda bir öncekinin içindeki yapıyı büyüterek gösteriyor.\n\n**Afişteki 3, 4 ve 5 numaralı kutularda gösterilen yapılar sırasıyla hangi seçenekte verilmiştir?**",
["Kromozom – DNA – Nükleotid","DNA – Kromozom – Nükleotid","Kromozom – Gen – DNA","Çekirdek – Kromozom – Gen"],
[None,"Kromozom, DNA'nın paketlenmiş hâlidir; DNA kromozomun içinde bulunur, sıralama ters kurulmuştur.",
 "5. kutudaki fosfat, şeker ve bazdan oluşan tek birim nükleotiddir; DNA ise 4. kutudaki uzun çift zincirdir.",
 "2. kutu zaten çekirdektir; 3. kutu çekirdeğin içindeki tek bir kromozomu gösterir."],
"Afişte her kutu bir öncekinin içindeki yapıyı büyütür: 2. kutu çekirdek, 3. kutu çekirdekten alınmış X biçimli kromozomdur. 4. kutudaki merdiven biçimli çift zincir kromozomu oluşturan DNA'dır; 5. kutuda ise fosfat, şeker ve bazdan oluşan tek bir nükleotid görülür. B seçeneği kromozom ile DNA'nın yerini değiştirir; oysa kromozom, DNA'nın paketlenmiş hâlidir.","P01")
# 2
GEM["P02"]=("""Four panels side by side, left to right, forming a zoom-in analogy, drawn as a clean educational illustration. Panel 1: a tall wooden bookcase with glass doors standing in a quiet reading room, its shelves full of books. Panel 2: a row of identical-looking thick encyclopedia volumes standing side by side on one shelf (about eight volumes, different spine colours, no titles). Panel 3: one encyclopedia volume lying open on a desk; the two open pages are covered with grey lines representing text, and exactly one paragraph on the right page is highlighted with a yellow marker. Panel 4: a magnified close-up of that highlighted paragraph showing it is built of a long row of small square coloured tiles in only four colours (red, blue, green, yellow) in an irregular order. No readable letters, no numbers, no words anywhere; text must be shown only as grey lines.""",["1","2","3","4"])
q("model_benzetme","görselli","orta",
"Kerem, kalıtsal yapıları bir ansiklopedi setine benzetmek için dört resim seçiyor. Resimlerde bir kitaplıktan başlayarak ansiklopedinin tek bir paragrafına kadar yakınlaşıyor.\n\n**Kerem'in resimleriyle kurduğu benzetmede hangi eşleştirme doğrudur?**",
["3. resimde işaretli paragraf – gen; 4. resimdeki renkli kareler – nükleotid",
 "2. resimdeki ciltler – gen; 3. resimde işaretli paragraf – DNA",
 "1. resimdeki kitaplık – kromozom; 2. resimdeki ciltler – nükleotid",
 "3. resimde işaretli paragraf – kromozom; 4. resimdeki renkli kareler – gen"],
[None,"Ciltler kromozomlara benzer; tek bir cilt birçok paragraf, yani birçok gen içerir. Paragraf DNA'nın tamamı değil, bir bölümüdür.",
 "Kitaplık bütün ciltleri barındıran çekirdeğe benzer; renkli kareler en küçük birim olduğu için nükleotiddir, ciltler değil.",
 "Paragraf tek bir ciltten küçük bir bölümdür; kromozom değil gen olabilir. Kareler de genin yapı birimi olan nükleotidlerdir."],
"Benzetmede kitaplık çekirdeğe, ciltler kromozomlara, bir cildin içindeki işaretli paragraf belirli bir bilgiyi taşıyan gene benzer. 4. resimde paragrafın yalnız dört renkten oluşan küçük karelerle kurulduğu görülür; bu kareler dört çeşit nükleotidi temsil eder. D seçeneği büyüklük ilişkisini bir basamak kaydırmıştır; paragraf bir cildin parçasıdır, cildin kendisi değildir.","P02")
# 3
CIZ["P03"]=nuk_parca()
q("kavram_iliskisi","görselli","kolay",
"Okulun fen kulübü, DNA'yı oluşturan birimlerden birini köpük toplar ve renkli kartonlarla modelliyor. Modelin parçaları numaralarla işaretlenmiş.\n\n**Modeldeki 1, 2 ve 3 numaralı parçalar sırasıyla neyi temsil eder?**",
["Fosfat – Şeker – Organik baz","Şeker – Fosfat – Organik baz","Organik baz – Şeker – Fosfat","Fosfat – Organik baz – Şeker"],
[None,"Beşgen biçimli parça şekeri temsil eder; yuvarlak parça fosfattır. İkisi yer değiştirilmiştir.",
 "Üzerinde G harfi bulunan dikdörtgen parça bazdır ve 3 numaradadır; sıralama ters çevrilmiştir.",
 "Baz, fosfata değil şekere bağlıdır; 2 numaralı beşgen parça şekerdir."],
"Modelde yuvarlak 1 numaralı parça fosfatı, ortadaki beşgen 2 numaralı parça şekeri, üzerinde G harfi yazan dikdörtgen 3 numaralı parça organik bazı (guanin) temsil eder. Bir nükleotidde fosfat ve baz şekere bağlıdır. B seçeneğini işaretleyen öğrenci şeker ile fosfatı karıştırmıştır; ders kitabı modellerinde şeker beşgenle gösterilir.","P03")
# 4
q("tanim_cikarim","bağlam","kolay",
"Biyoloji dergisinde çıkan bir yazıda şu bilgi veriliyor: \"Bu birimler dört çeşittir ve yalnızca taşıdıkları organik bazla birbirinden ayrılır. Binlercesi art arda dizilerek kalıtsal bilgiyi taşıyan uzun molekülü oluşturur.\"\n\n**Yazıda sözü edilen birim aşağıdakilerden hangisidir?**",
["Nükleotid","Gen","Kromozom","Hücre çekirdeği"],
[None,"Genler dört çeşitle sınırlı değildir; bir canlıda binlerce farklı gen bulunur ve her biri birçok nükleotidden oluşur.",
 "Kromozom, DNA'nın paketlenmiş hâlidir; bazla değil içerdiği DNA ile tanımlanır.",
 "Çekirdek kalıtsal maddeyi barındıran hücre bölümüdür; dizilerek molekül oluşturan bir birim değildir."],
"Yazıdaki iki ipucu belirleyicidir: birimler dört çeşittir ve yalnız bazlarıyla ayrılır. Bu tanım adenin, timin, guanin ya da sitozin taşıyan dört çeşit nükleotide uyar; nükleotidler art arda dizilerek DNA'yı oluşturur. Gen seçeneği güçlü çeldiricidir ama genler sayıca çok fazladır ve her gen çok sayıda nükleotidden oluşur.")
# 5
CIZ["P05"]=dna("ATGGCATTCGAC",vurgu=[(0,3,"1. bölüm","#c62828"),(5,8,"2. bölüm","#1565c0")],gen=(6,2.5))
q("kavram_iliskisi","görselli","orta",
"Bir genetik laboratuvarında çalışan uzman, bir bitkinin DNA'sının küçük bir parçasını modelliyor. Modelde, bitkinin farklı iki özelliğini belirleyen iki bölüm renkli parantezlerle işaretlenmiş.\n\n**Uzmanın modeline göre aşağıdakilerden hangisi söylenebilir?**",
["Bir DNA molekülü birden fazla gen taşıyabilir.","Bir gen yalnızca tek bir nükleotidden oluşur.","Her gende dört çeşit bazdan yalnız biri bulunur.","Genler DNA'nın dışında, kromozomun yüzeyinde yer alır."],
[None,"Parantezle işaretli her bölüm dört nükleotid çiftini kapsar; gen tek bir nükleotid değildir.",
 "1. bölümün üst zincirinde A, T ve G; 2. bölümünkinde A, T ve C bulunur. Bir gende farklı bazlar yer alır.",
 "Modelde genler DNA zincirinin kendi bölümleridir; DNA'dan ayrı yapılar değildir."],
"Modelde aynı DNA parçasının üzerinde iki ayrı özelliği belirleyen iki bölüm işaretlenmiştir; her bölüm bir gendir. Yani tek bir DNA molekülü birçok gen taşır. Her parantezin içinde birkaç nükleotid ve farklı bazlar bulunduğu için B ve C yanlıştır; D seçeneği genlerin DNA'nın bir parçası olduğunu gözden kaçırır.","P05")
# 6
CIZ["P06"]=cubukg(["Sirke sineği","Bezelye","Mısır","İnsan","Şempanze","Patates","Köpek"],[8,14,20,46,48,48,78],"Vücut hücresindeki\nkromozom sayısı",renk="#7e57c2",ylim=(0,88),gen=(6,3.1),fs=8.6)
q("veri_yorumlama","grafikli","orta",
"Bilim fuarına hazırlanan Ece, farklı canlıların vücut hücrelerindeki kromozom sayılarını bir ansiklopediden derleyip sütun grafiğine dönüştürüyor.\n\n**Ece'nin grafiğinden aşağıdaki sonuçlardan hangisi çıkarılabilir?**",
["Kromozom sayısı, canlının yapısal olarak gelişmiş olup olmadığını göstermez.","Kromozom sayısı arttıkça canlının vücut büyüklüğü de artar.","Kromozom sayıları aynı olan canlılar aynı türdendir.","Bitkilerin kromozom sayısı hayvanlarınkinden her zaman azdır."],
[None,"Köpeğin 78 kromozomu insanınkinden fazladır ama insandan büyük değildir; grafik bu genellemeyi desteklemez.",
 "Şempanze ile patatesin kromozom sayısı aynıdır (48) ama ikisi çok farklı canlılardır.",
 "Patates (bitki) 48 kromozomla insandan (46) fazla kromozoma sahiptir."],
"Grafikte köpek 78 kromozomla insandan (46) fazla, patates ve şempanze ise eşit (48) kromozoma sahiptir. Bu veriler kromozom sayısıyla canlının gelişmişliği ya da büyüklüğü arasında bir ilişki olmadığını gösterir. C seçeneği güçlü çeldiricidir; aynı sayıda kromozom taşıyan canlılar farklı türlerden olabilir, çünkü kromozomlardaki genler farklıdır.","P06")
# 7
CIZ["P70"]=tab(["Özellik","DNA açılmış\nhâldeyken","DNA paketlenmiş\nhâldeyken"],[["Kapladığı uzunluk","85 mm","0,01 mm"],["Nükleotid çifti sayısı","249 milyon","249 milyon"],["Taşıdığı gen sayısı","Yaklaşık 2000","Yaklaşık 2000"]],gen=(5.6,1.9))
q("veri_yorumlama","tablolu","orta",
"Bilim müzesinde çalışan Selin, insanın en büyük kromozomunu tanıtacağı pano için bu kromozomdaki tek DNA molekülünün açılmış ve paketlenmiş hâllerini karşılaştırıyor.\n\n**Selin'in tablosuna göre DNA paketlenirken ne olmuştur?**",
["DNA sıkıca katlanıp kısalmış, taşıdığı kalıtsal bilgi değişmemiştir.","Nükleotidlerin çoğu DNA'dan ayrılmış, kalan DNA kısalmıştır.","Genler birleşerek daha az sayıda ama daha uzun gene dönüşmüştür.","DNA kısalmış, bu yüzden taşıdığı gen sayısı da azalmıştır."],
[None,"Kısalmayı parça kaybına bağlar; tabloda nükleotid çifti sayısı iki hâlde de 249 milyondur.",
 "Paketlenmeyi genlerin birleşmesi sanır; gen sayısı iki hâlde de yaklaşık 2000'dir.",
 "Uzunluk azalınca bütün değerlerin azalacağını düşünür; tabloda yalnız kaplanan uzunluk değişmiştir."],
"Tabloda değişen ve değişmeyen ayrılır. Kaplanan uzunluk 85 mm'den 0,01 mm'ye inmiştir; nükleotid çifti ve gen sayısı ise aynıdır. DNA proteinlere sarılıp katlanarak kısalır ve kalınlaşır, böylece kromozom olarak görünür. Nükleotidler kaybolmadığı ve genler azalmadığı için kalıtsal bilgi değişmez.","P70",kurgu="KG2",islev="Öğrenci paketlenme sırasında hangi özelliğin değiştiği bilgisini yalnız görselden alır.")
# 8
CIZ["P71"]=tab(["Tüp","Kapsüllü bakterilerden\nalınan sıvıya yapılan işlem","Kapsülsüz bakterilerde\nkapsül oluşumu"],[["1","İşlem yapılmadı","Oluştu"],["2","Proteinler parçalandı","Oluştu"],["3","DNA parçalandı","Oluşmadı"]],gen=(6,2.0))
q("hipotez_sinama","tablolu","orta",
"1940'lı yıllarda bilim insanları, kapsüllü bakterilerden elde ettikleri sıvıyı kapsülsüz bakterilerin bulunduğu tüplere ekliyor. Kapsülsüz bakterilerin kapsül oluşturmaya başlayıp başlamadığını gözlüyorlar.\n\n**Deneyin sonuçları \"Kapsül oluşturma bilgisini DNA taşır.\" hipotezi için ne gösterir?**",
["Destekler; kapsül oluşturma bilgisi yalnız DNA parçalandığında aktarılamamıştır.","Çürütür; proteinler parçalandığında da bakteriler kapsül oluşturmuştur.","Destekler; DNA parçalandığında bakteriler daha çok kapsül oluşturmuştur.","Bilgi vermez; üç tüpe farklı işlem yapıldığı için sonuçlar karşılaştırılamaz."],
[None,"2. tüpün sonucunu ters yorumlar; proteinsiz de kapsül oluşması bilginin proteinde olmadığını gösterir ve hipotezi destekler.",
 "Doğru yargıya yanlış veriyle ulaşır; tabloda DNA'sı parçalanan 3. tüpte kapsül oluşmamıştır.",
 "Farklı işlemi deneyin hatası sanır; değiştirilen etken zaten sıvıya yapılan işlemdir, sonuçlar bu yüzden karşılaştırılır."],
"1. tüp, bilginin sıvıyla aktarılabildiğini gösterir. Proteinler parçalanınca kapsül yine oluşmuş, DNA parçalanınca oluşmamıştır. Demek ki kapsül oluşturma bilgisi proteinde değil DNA'dadır; hipotez desteklenir. Kalıtsal özelliklerin bilgisini DNA'nın belirli bölümleri olan genler taşır.","P71",kurgu="KG18",islev="Öğrenci hangi işlemden sonra kapsül oluşmadığı bilgisini yalnız görselden alır.")
# 9
CIZ["P72"]=tab(["Yapı","Bir insanın vücut hücresindeki\nyaklaşık miktarı"],[["K","46"],["L","20 000 farklı çeşit"],["M","6 milyar çift"]],gen=(4.6,1.9))
q("kavram_iliskisi","görselli","kolay",
"Nehir, bilim şenliğindeki standına \"Hücremizde kaç tane var?\" başlıklı bir bilmece hazırlıyor. Kromozom, gen ve nükleotidin adlarını gizleyip yalnız miktarlarını yazıyor.\n\n**Nehir'in bilmecesindeki K, L ve M sırasıyla hangi yapılardır?**",
["Kromozom – Gen – Nükleotid","Gen – Kromozom – Nükleotid","Kromozom – Nükleotid – Gen","Nükleotid – Gen – Kromozom"],
[None,"Bir kromozomda çok sayıda gen bulunduğunu atlar; gen sayısı kromozom sayısından az olamaz.",
 "Bir genin çok sayıda nükleotidden oluştuğunu atlar; nükleotidler genlerden çok daha fazladır.",
 "Büyük yapının sayısını da büyük sanır; en küçük yapı birimi olan nükleotid en çok bulunandır."],
"Büyük yapı küçük yapılardan oluştuğu için küçük olanın sayısı daha fazladır. İnsanın vücut hücrelerinde 46 kromozom vardır (K). Kromozomlardaki DNA üzerinde yaklaşık 20 000 çeşit gen bulunur (L). Her gen çok sayıda nükleotidden oluştuğu için miktarı en fazla olan nükleotiddir (M).","P72",kurgu="KG3",islev="Öğrenci yapıların hücredeki miktarı bilgisini yalnız görselden alır.")
# 10
q("olumsuz_kok","bağlam","kolay",
"Fen öğretmeni Gül Hanım, tahtaya DNA ile ilgili beş bilgi kartı asmış, öğrencilerinden yanlış olan kartı bulmalarını istiyor.\n\n**Gül Hanım'ın kartlarından hangisindeki bilgi <u>yanlıştır</u>?**",
["Bir canlının sinir hücresi ile deri hücresi farklı DNA taşır.",
 "DNA, kalıtsal bilgiyi taşıyan moleküldür.",
 "DNA'yı oluşturan nükleotidler dört çeşittir.",
 "DNA, hücre bölünmesi sırasında paketlenerek kromozomları oluşturur."],
[None,"DNA'nın kalıtsal bilgiyi taşıdığı doğrudur.",
 "Adenin, timin, guanin ve sitozin taşıyan dört çeşit nükleotid vardır; bilgi doğrudur.",
 "Bölünme sırasında DNA kısalıp kalınlaşarak kromozomları oluşturur; bilgi doğrudur."],
"Bir canlının vücut hücrelerinin hepsi tek bir zigotun bölünmesiyle oluştuğu için aynı DNA'yı taşır. Sinir ve deri hücrelerinin farklı görünüp farklı iş yapması, aynı DNA'daki farklı genlerin kullanılmasından kaynaklanır. Diğer üç kart doğru bilgiler içerir.")
# 11
GEM["P11"]=("""Three panels side by side showing a simple kitchen activity at a school lab table, clean educational illustration. Panel 1: a ripe strawberry inside a sealed transparent zip bag being squashed by two hands; next to it a small clear cup with a mixture of water, a little dish soap and salt. Panel 2: the pink strawberry mush being poured through a coffee filter in a funnel into a clear test tube. Panel 3: the test tube held upright: the lower half is pink liquid, and on top of it there is a clear layer of ice-cold alcohol; at the border between the two layers a white, cloudy, stringy, thread-like clump is clearly floating, and a wooden stick is lifting some of the white threads. No text, no labels, no numbers.""",["1. adım","2. adım","3. adım"])
q("deney_yorumlama","görselli","orta",
"Yusuf, fen kulübünde çilekten DNA elde etme etkinliğini resimdeki adımlarla yapıyor. Son adımda, tüpteki iki sıvı katmanın birleştiği yerde beyaz ve iplik gibi bir yapı topluyor.\n\n**Yusuf'un son adımda topladığı beyaz yapı hakkında söylenenlerden hangisi doğrudur?**",
["Çok sayıda hücreden çıkan DNA moleküllerinin bir araya toplanmasıyla görünür hâle gelmiştir.",
 "Tek bir DNA molekülüdür; çıplak gözle görülebilecek kadar büyüktür.",
 "Çileğin hücrelerinden çıkan tek bir kromozomdur.",
 "Deterjan ile tuzun tepkimesinden oluşan yeni bir maddedir."],
[None,"Tek bir DNA molekülü çıplak gözle görülemez; gözle görülen, milyonlarca DNA'nın bir araya toplanmış yığınıdır.",
 "Ezilen çilekte çok sayıda hücre vardır; beyaz iplikler tek bir kromozom değil, birçok hücrenin DNA'sıdır.",
 "Deterjan hücre ve çekirdek zarlarını parçalamak için kullanılır; beyaz yapı çileğin hücrelerinden çıkan DNA'dır."],
"1. ve 2. adımlarda çilek ezilip deterjanlı, tuzlu su ile karıştırılır; deterjan hücre ve çekirdek zarlarını parçalayarak DNA'nın açığa çıkmasını sağlar. 3. adımda soğuk alkol eklenince çok sayıda hücreden çıkan DNA molekülleri iki katmanın sınırında bir araya toplanır ve beyaz iplikler hâlinde görünür. B seçeneği yaygın bir yanılgıdır; tek bir DNA molekülü mikroskopla bile zor ayırt edilir.","P11")
# 12
def _iki_birey(ax):
    _lad(ax,0,1.4,"GATTCAGC",alt=None,s=.8); _lad(ax,0,-1.3,"GATCCAGC",alt=None,s=.8)
    ax.text(-.75,2.3,"Ada",ha="right",va="center",fontsize=10,weight="bold"); ax.text(-.75,-.4,"Ela",ha="right",va="center",fontsize=10,weight="bold")
    ax.add_patch(mp.Rectangle((2.05,-1.4),.7,4.0,fc="none",ec="#c62828",ls="--",lw=1.6))
    ax.set_xlim(-1.6,6.4); ax.set_ylim(-1.6,2.7); ax.set_aspect("equal"); ax.axis("off")
CIZ["P12"]=(_iki_birey,(5.2,2.6))
q("neden_sonuc","görselli","orta",
"Ada ile kuzeni Ela'nın aynı gene ait DNA parçalarının bir zinciri modellenmiş. İki modelde farklı olan konum kesikli çerçeveyle gösterilmiş. Ada'nın gözleri kahverengi, Ela'nınki mavidir.\n\n**Modellere göre iki kişinin göz rengi farkı en çok neyle açıklanabilir?**",
["Aynı gendeki nükleotidlerin diziliş sırasının farklı olmasıyla",
 "Ela'nın DNA'sında daha az çeşit nükleotid bulunmasıyla",
 "Ada'nın hücrelerinde daha fazla kromozom bulunmasıyla",
 "Genlerin birinde şeker, ötekinde fosfat bulunmasıyla"],
[None,"İki modelde de A, T, G ve C bulunur; nükleotid çeşidi aynıdır.",
 "Modeller kromozom sayısı hakkında bilgi vermez; insanların vücut hücrelerinde kromozom sayısı aynıdır (46).",
 "Her nükleotidde hem şeker hem fosfat bulunur; farkı oluşturan bazların sırasıdır."],
"Modeller aynı gene ait iki zinciri gösterir; dördüncü konumda Ada'da T, Ela'da C bulunur, diğer konumlar aynıdır. Gendeki nükleotidlerin dizilişi değişince bu genin belirlediği özellik de farklı olabilir. B seçeneği yanlıştır; iki modelde de dört çeşit nükleotidin hepsi kullanılmıştır, fark yalnız sıralamadadır.","P12")
# 13
q("oncullu","öncüllü","zor",
"Emre, \"Bir insanın kas hücresi ile kemik hücresi karşılaştırılırsa\" diye başlayan üç cümle yazıyor:\n\nI. İki hücrenin çekirdeğinde aynı sayıda kromozom bulunur.\nII. İki hücrenin DNA'sındaki nükleotid dizilişi aynıdır.\nIII. İki hücre aynı genleri taşıdığı için aynı işi yapar.\n\n**Emre'nin cümlelerinden hangileri doğrudur?**",
ONC,["II de doğrudur; iki hücre aynı zigottan geldiği için DNA dizilişleri aynıdır.",None,"III yanlıştır; aynı genleri taşıyan hücreler farklı genleri kullanarak farklı işler yapar.","I de doğrudur; bir insanın vücut hücrelerinin hepsinde 46 kromozom vardır; III ise yanlıştır."],
"Kas ve kemik hücreleri aynı zigotun bölünmesiyle oluştuğu için ikisinde de 46 kromozom (I) ve aynı nükleotid dizilişine sahip DNA (II) bulunur. Ancak hücreler aynı genleri taşısa da her hücrede farklı genler kullanılır; bu yüzden kas hücresi kasılır, kemik hücresi destek dokusu oluşturur. III, aynı genleri taşımayı aynı işi yapmakla karıştırır.",None,sira=True,dogru="I ve II")
# 14
GEM["P14"]=("""Two panels side by side, clean textbook illustration of light microscope views, both circular microscope fields with a light background. Panel 1: a field of onion root tip cells, rectangular cells arranged in rows; most cells show a round nucleus with a fine, grainy, evenly coloured interior and no distinct rod shapes. Panel 2: the same type of onion root tip cells, but in the centre one cell clearly shows many short, thick, dark purple, rod-shaped and X-shaped bodies gathered in the middle of the cell, while the neighbouring cells look like those in panel 1. Use purple stain colours. No text, no numbers, no arrows.""",["1. görüntü","2. görüntü"])
q("karsilastirma","görselli","kolay",
"Bir lise öğrencisi, boyanmış soğan kökü hücrelerini mikroskopta inceleyip iki farklı alanın fotoğrafını çekiyor. Fotoğraflardan birinde bir hücrenin içinde kısa ve kalın çubuklar seçiliyor.\n\n**Fotoğraflardaki çubuk biçimli yapılar ve bu yapıların görüldüğü hücre için hangisi doğrudur?**",
["Kromozomlardır; 2. görüntüdeki hücre bölünmektedir.","Genlerdir; 1. görüntüdeki hücreler bölünmektedir.","Nükleotidlerdir; 2. görüntüdeki hücre bölünmektedir.","Kromozomlardır; 1. görüntüdeki hücreler bölünmektedir."],
[None,"Genler DNA'nın bölümleridir; ışık mikroskobunda çubuk olarak görülemez.",
 "Nükleotidler tek tek mikroskopta görülemeyecek kadar küçüktür.",
 "1. görüntüde çekirdeklerin içi dağınıktır; belirgin çubuklar yalnız 2. görüntüdeki hücrede vardır."],
"2. görüntüdeki hücrede görülen kısa, kalın, koyu boyanmış çubuklar kromozomlardır. DNA, hücre bölünmeye başlarken paketlenip kısalıp kalınlaştığı için kromozomlar yalnız bölünen hücrelerde belirgin görülür. 1. görüntüdeki hücrelerde DNA ince ve dağınık olduğundan çubuk biçimli yapılar görülmez; D seçeneği bu farkı gözden kaçırır.","P14")
# 15
CIZ["P15"]=agac(["Nükleotid, DNA'nın yapı birimidir.","Gen, kromozomun içinde bulunur.","DNA, hücre çekirdeğinde bulunur.",
 "Kromozom sayısı arttıkça canlı gelişmiş olur.","Bütün nükleotidlerde aynı baz bulunur.","DNA yalnız bölünen hücrede bulunur.","Her nükleotidde bir fosfat bulunur."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P15",kurgu="KG6",
 k="Kerem, dershane koridorundaki dallanmış ağaç panosunda parmağıyla okları izleyerek 4. çıkışa varıyor. Panonun arkasındaki yanıt kâğıdına bakan arkadaşı, \"Üç kararından yalnız biri hatalı.\" diyor.\n\n**Kerem hangi ifadede yanlış oka sapmıştır?**",
 s=["Gen, kromozomun içinde bulunur.",
 "Nükleotid, DNA'nın yapı birimidir.",
 "Bütün nükleotidlerde aynı baz bulunur.",
 "Kromozom sayısı arttıkça canlı gelişmiş olur."],
 cel=[None,
 "Kerem bu ifadede D okunu izlemiştir; DNA nükleotidlerden oluştuğu için kararı doğrudur.",
 "Kerem bu ifadede Y okunu izlemiştir; nükleotidlerde dört farklı baz bulunabildiği için kararı doğrudur.",
 "4. çıkışa giden yol bu kutudan geçmez; buraya ikinci ifadede D diyenler gelir."],
 coz="4. çıkışa D, Y, Y yoluyla varılır. Nükleotid DNA'nın yapı birimidir (D doğru), nükleotidlerin bazları farklı olabilir (Y doğru). Gen DNA'nın bir bölümü, DNA da kromozomun yapısında olduğundan gen kromozomda bulunur; Kerem bu ifadeye Y diyerek yanılmıştır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))

# 16
def _ic_ice(ax):
    et=["Hücre çekirdeği","Kromozom","Gen","DNA","Nükleotid"]; renk=["#ede7f6","#d1c4e9","#c5e1a5","#b3e5fc","#ffe0b2"]
    for i,(t,c) in enumerate(zip(et,renk)):
        w=6-1.15*i; h=3.4-.62*i
        ax.add_patch(mp.Ellipse((0,-.3*i),w,h,fc=c,ec="#555",lw=1.3))
        ax.text(0,h/2-.3*i-.3 if i<4 else -.3*i,t,ha="center",va="center",fontsize=9.5,weight="bold")
    ax.set_xlim(-3.1,3.1); ax.set_ylim(-1.85,1.8); ax.set_aspect("equal"); ax.axis("off")
CIZ["P16"]=(_ic_ice,(4.6,2.8))
q("hata_bulma","görselli","orta",
"Arda, kalıtsal yapıların birbirinin içinde nasıl yer aldığını iç içe çizdiği halkalarla gösteriyor. Öğretmeni şemada bir yanlışlık olduğunu söylüyor.\n\n**Arda'nın şemasını düzeltmek için ne yapılmalıdır?**",
["Gen ile DNA'nın yerleri değiştirilmelidir.","Kromozom ile hücre çekirdeğinin yerleri değiştirilmelidir.","Nükleotid ile gen'in yerleri değiştirilmelidir.","Nükleotid en dış halkaya taşınmalıdır."],
[None,"Kromozomlar çekirdeğin içinde bulunur; bu iki halka doğru sıradadır.",
 "Gen nükleotidlerden oluşur; nükleotid genin içindedir, sıra doğrudur.",
 "Nükleotid kalıtsal yapıların en küçük birimidir; en içte yer almalıdır."],
"Şemada her halka içindeki halkayı kapsamalıdır. Çekirdek kromozomları, kromozom DNA'yı, DNA genleri, gen de nükleotidleri içerir. Arda'nın şemasında DNA genin içine çizilmiştir; oysa gen DNA'nın belirli bir bölümüdür. Gen ile DNA'nın yerleri değiştirilirse şema doğru olur.","P16")
# 17
q("surec_siralama","bağlam","kolay",
"Duru, DNA'nın kromozom hâline gelişini anlatan dört kartı karışık olarak masaya koymuş:\nI. Nükleotidler art arda bağlanarak uzun zincirler oluşturur.\nII. DNA, özel proteinlerin etrafına sarılarak paketlenir.\nIII. Paketlenen DNA kısalıp kalınlaşır ve kromozom olarak belirginleşir.\nIV. Fosfat, şeker ve organik baz birleşerek nükleotidi oluşturur.\n\n**Duru kartları baştan sona doğru hangi sırayla dizmelidir?**",
["IV – I – II – III","I – IV – II – III","IV – II – I – III","II – IV – I – III"],
[None,"Zincirin kurulabilmesi için önce nükleotidlerin oluşması gerekir; IV ile I yer değiştirmiştir.",
 "Paketlenecek bir DNA zinciri olmadan sarılma gerçekleşemez; I, II'den önce gelmelidir.",
 "Paketlenme, en küçük birimler oluşmadan başlayamaz; sıra tersten kurulmuştur."],
"En küçük birimden başlanır: önce fosfat, şeker ve baz birleşip nükleotidi oluşturur (IV). Nükleotidler art arda bağlanınca DNA zinciri ortaya çıkar (I). DNA proteinlerin etrafına sarılarak paketlenir (II) ve hücre bölünürken kısalıp kalınlaşarak kromozom olarak görünür (III). B seçeneği nükleotid oluşmadan zincir kurulabileceğini varsayar.")
# 18
q("varsayim","bağlam","zor",
"Bir bilim kurgu öyküsünde, başka bir gezegendeki canlıların DNA'sının dört değil yalnızca iki çeşit nükleotidden oluştuğu anlatılıyor. Öyküdeki canlıların genleri de Dünya'daki canlılarınki kadar uzun.\n\n**Öyküdeki durum gerçek olsaydı Dünya'daki canlılarla karşılaştırıldığında ne beklenirdi?**",
["Aynı uzunluktaki genlerle kurulabilecek farklı diziliş sayısı azalırdı.",
 "Canlıların kromozom sayısı yarıya inerdi.",
 "Genler nükleotidlerden oluşmaz, doğrudan bazlardan oluşurdu.",
 "Canlıların hepsi aynı özelliklere sahip olurdu."],
[None,"Nükleotid çeşidi ile kromozom sayısı arasında doğrudan bir ilişki yoktur.",
 "Nükleotid çeşidi azalsa da genler yine fosfat, şeker ve bazdan oluşan nükleotidlerle kurulur.",
 "İki çeşit nükleotidle de farklı diziler oluşturulabilir; çeşitlilik azalır ama tamamen ortadan kalkmaz."],
"Genlerin taşıdığı bilgi nükleotidlerin diziliş sırasından gelir. Dört çeşit yerine iki çeşit nükleotid kullanılırsa aynı uzunluktaki bir gende kurulabilecek farklı dizilerin sayısı çok azalır; bu da taşınabilecek bilgi çeşitliliğini kısıtlar. D seçeneği güçlü çeldiricidir ama iki çeşitle de farklı sıralamalar yapılabildiği için bütün canlıların aynı olması beklenmez.",kurgu="KG5")
# 19
def _bant(ax):
    _krom(ax,1.0,1.1,h=2.6,w=.42,fc="#b39ddb",ec="#311b92",bant=[(.88,"#e53935"),(.62,"#43a047"),(.2,"#1e88e5")],sent=.45)
    for o,t in ((.88,"1"),(.62,"2"),(.2,"3")):
        y=1.1-2.6*.45+o*2.6; ax.plot([1.5,2.1],[y,y],c="#555",lw=.8); _no(ax,2.3,y,t)
    ax.text(3.1,2.15,"1: çiçek rengini belirleyen bölüm",fontsize=9,va="center")
    ax.text(3.1,1.6,"2: tohum şeklini belirleyen bölüm",fontsize=9,va="center")
    ax.text(3.1,1.05,"3: gövde boyunu belirleyen bölüm",fontsize=9,va="center")
    ax.set_xlim(0,7.6); ax.set_ylim(-.3,2.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P19"]=(_bant,(5.6,2.2))
q("gorus_degerlendirme","görselli","zor",
"Bir öğretmen, bezelye bitkisine ait bir kromozomun modelini gösteriyor. Modelde üç bölüm renkli bantlarla işaretlenmiş ve her bandın neyi belirlediği yanına yazılmış.\nTuna: \"1, 2 ve 3 numaralı bölümler, aynı DNA molekülü üzerindeki farklı genlerdir.\"\nLina: \"Bantların her biri ayrı bir kromozomdur; bu yüzden üç özelliği belirlerler.\"\nBerk: \"Her bant tek bir nükleotidden oluştuğu için farklı renkte gösterilmiştir.\"\n\n**Öğretmenin modeline göre hangi öğrencinin görüşü doğrudur?**",
["Yalnız Tuna","Yalnız Lina","Tuna ve Berk","Lina ve Berk"],
[None,"Modeldeki üç bant tek bir kromozomun üzerindedir; bantlar ayrı kromozomlar değil, o kromozomdaki DNA'nın bölümleridir.",
 "Tuna haklıdır ama Berk yanılır: bir özelliği belirleyen bölüm çok sayıda nükleotid içerir.",
 "İki görüş de modelle çelişir: bantlar tek kromozom üzerindedir ve her biri birçok nükleotid içerir."],
"Modelde tek bir kromozom vardır ve üç farklı özelliği belirleyen üç bölüm aynı kromozomun üzerinde işaretlenmiştir. Kromozom tek bir DNA molekülünün paketlenmiş hâli olduğuna göre bu bölümler aynı DNA üzerindeki farklı genlerdir; Tuna haklıdır. Lina bir kromozomun birçok gen taşıyabildiğini gözden kaçırmış, Berk ise geni tek bir nükleotid sanmıştır.","P19")
# 20
def _setler(ax):
    D=[("1",[("f","#ce93d8")]*3+[("s","#ffcc80")]*3+[("b",c) for c in ("#ef9a9a","#90caf9","#a5d6a7")]),
       ("2",[("f","#ce93d8")]*4+[("s","#ffcc80")]*4+[("b",c) for c in ("#ef9a9a","#90caf9","#a5d6a7","#fff176")]),
       ("3",[("f",c) for c in ("#ce93d8","#80cbc4","#ffab91","#e6ee9c")]+[("s","#ffcc80")]*4+[("b","#ef9a9a")]*4),
       ("4",[("s","#ffcc80")]*4+[("b",c) for c in ("#ef9a9a","#90caf9","#a5d6a7","#fff176")])]
    for k,(et,parca) in enumerate(D):
        x0=k*3.1; ax.add_patch(mp.FancyBboxPatch((x0,0),2.8,2.6,boxstyle="round,pad=.05",fc="#fafafa",ec="#90a4ae"))
        sat={"f":[],"s":[],"b":[]}
        for t,c in parca: sat[t].append(c)
        for r,t in enumerate(("f","s","b")):
            y=2.15-r*.8
            for j,c in enumerate(sat[t]):
                x=x0+.4+j*.62
                if t=="f": _fosfat(ax,x,y,.17,fc=c)
                elif t=="s": _seker(ax,x,y,.25)
                else: ax.add_patch(mp.Rectangle((x-.2,y-.14),.4,.28,fc=c,ec="#333"))
        _no(ax,x0+1.4,-.35,et)
    ax.add_patch(mp.Circle((.25,-1.05),.14,fc="#ce93d8",ec="#4a148c")); ax.text(.5,-1.05,"Fosfat",va="center",fontsize=9)
    _seker(ax,3.0,-1.05,.2); ax.text(3.3,-1.05,"Şeker",va="center",fontsize=9)
    ax.add_patch(mp.Rectangle((5.7,-1.19),.4,.28,fc="#eee",ec="#333")); ax.text(6.25,-1.05,"Organik baz (renkler farklı bazlar)",va="center",fontsize=9)
    ax.set_xlim(-.15,12.3); ax.set_ylim(-1.4,2.75); ax.set_aspect("equal"); ax.axis("off")
CIZ["P20"]=(_setler,(6.2,2.3))
q("karar_tercih","görselli","zor",
"Bir öğretmen, öğrencilerinin DNA'da bulunan bütün nükleotid çeşitlerini birer tane modellemesini istiyor. Elinde parça sayıları ve renkleri farklı dört malzeme seti var.\n\n**Öğretmenin bu iş için seçmesi gereken set hangisidir?**",
["2","1","3","4"],
[None,"1. sette yalnız üç renk baz vardır; dört çeşit nükleotidin biri eksik kalır.",
 "3. sette bütün bazlar aynı renktedir; nükleotidler bazlarıyla ayrıldığı için dört çeşit gösterilemez.",
 "4. sette fosfat yoktur; fosfatı olmayan bir parça nükleotid modeli olamaz."],
"Dört çeşit nükleotid modellemek için her nükleotidde bir fosfat, bir şeker ve birbirinden farklı dört bazdan biri gerekir. 2. sette dört fosfat, dört şeker ve dört farklı renkte baz vardır. 3. setin güçlü bir çeldirici olmasının nedeni dört farklı renkte parça içermesidir; ancak farklı olan fosfatlardır, oysa nükleotidleri birbirinden ayıran fosfat değil bazdır.","P20")
# 21
CIZ["P21"]=tab(["Canlı","Vücut hücresindeki\nkromozom sayısı","Yaklaşık gen sayısı"],[["İnsan","46","20 000"],["Köpek","78","19 000"],["Pirinç","24","37 000"],["Sirke sineği","8","14 000"]],gen=(5.2,2.3),sut=[.3,.35,.35])
q("veri_yorumlama","tablolu","zor",
"Bir araştırma raporunda dört canlının kromozom sayıları ve DNA'larında bulunan yaklaşık gen sayıları bir tabloda karşılaştırılıyor.\n\n**Tablodaki verilerle aşağıdaki sonuçlardan hangisine ulaşılabilir?**",
["Kromozom sayısı fazla olan bir canlının gen sayısı daha az olabilir.","Gen sayısı arttıkça canlının kromozom sayısı da artar.","Her kromozom yalnızca bir gen taşır.","Bitkilerin gen sayısı hayvanlarınkinden her zaman azdır."],
[None,"Pirinçte gen sayısı en fazladır ama kromozom sayısı köpekten ve insandan azdır; böyle bir orantı yoktur.",
 "Sirke sineğinin 8 kromozomunda yaklaşık 14 000 gen vardır; bir kromozom çok sayıda gen taşır.",
 "Tablodaki tek bitki olan pirincin gen sayısı hayvanlarınkinden fazladır."],
"Köpeğin 78 kromozomu olduğu hâlde yaklaşık 19 000 geni vardır; yalnız 24 kromozomu olan pirinçte ise yaklaşık 37 000 gen bulunur. Bu, kromozom sayısıyla gen sayısının birlikte artmadığını gösterir. Sirke sineğinin 8 kromozomunda 14 000 civarında gen bulunması da her kromozomun çok sayıda gen taşıdığını gösterir; C seçeneği bu veriyle çelişir.","P21")
# 22
q("neden_sonuc","uzun şıklı","orta",
"Adli tıp uzmanı, olay yerinde bulunan bir saç telinin kökündeki hücrelerden DNA elde ediyor. Bu DNA'yı, şüpheliden pamuklu çubukla alınan ağız içi hücrelerinin DNA'sıyla karşılaştırıyor.\n\n**Uzmanın farklı vücut bölgelerinden alınan hücrelerin DNA'larını karşılaştırabilmesinin nedeni aşağıdakilerden hangisidir?**",
["Bir insanın vücut hücrelerinin hepsi aynı zigottan oluştuğu için aynı DNA'yı taşır.",
 "Saç kökü ve ağız içi hücreleri, vücudun en çok DNA taşıyan hücreleridir.",
 "DNA yalnız saç ve ağız hücrelerinde bulunduğu için bu hücreler seçilmiştir.",
 "İnsanların hepsinin DNA'sındaki nükleotid dizilişi aynı olduğu için karşılaştırma kolaydır."],
[None,"Vücut hücrelerinin DNA'sı aynıdır; bu hücrelerin örnek olarak seçilmesi yalnız kolay alınabilmelerinden kaynaklanır.",
 "Çekirdekli bütün vücut hücrelerinde DNA bulunur; DNA belirli dokulara özgü değildir.",
 "İnsanların DNA dizilişleri (tek yumurta ikizleri dışında) birbirinden farklıdır; karşılaştırmanın anlamlı olmasının nedeni de budur."],
"Bir insanın bütün vücut hücreleri tek bir zigotun bölünmesiyle oluştuğundan, çekirdekli her vücut hücresinde aynı nükleotid dizilişine sahip DNA bulunur. Bu yüzden saç kökündeki DNA ile ağız içi hücresindeki DNA aynı kişiye aitse eşleşir. D seçeneği tersini söyler; kişilerin DNA dizilişleri farklı olmasaydı karşılaştırma kimin olduğunu göstermezdi.")
# 23
CIZ["P23"]=tab(["Tüp","Meyve","Deterjanlı tuzlu su","Eklenen alkolün sıcaklığı"],[["K","100 g çilek","10 mL","Buz gibi soğuk"],["L","100 g çilek","10 mL","Oda sıcaklığında"],["M","50 g çilek","10 mL","Buz gibi soğuk"],["N","100 g muz","10 mL","Oda sıcaklığında"]],gen=(5.8,2.2),sut=[.1,.22,.3,.38])
q("deney_tasarimi","görselli","zor",
"Su, \"Alkolün sıcaklığı, meyveden elde edilen DNA miktarını etkiler mi?\" sorusunu araştırmak için dört tüp hazırlıyor ve tüplere yaptıklarını bir tabloya yazıyor.\n\n**Su'nun araştırma sorusunu yanıtlamak için hangi iki tüpü karşılaştırması gerekir?**",
["K ve L","K ve M","L ve N","M ve N"],
[None,"K ile M'de alkol sıcaklığı aynıdır; değişen meyve miktarıdır.",
 "L ile N'de alkol sıcaklığı aynıdır; değişen meyve çeşididir.",
 "M ile N'de meyve miktarı, meyve çeşidi ve alkol sıcaklığı birlikte değişmiştir; hangisinin etkili olduğu anlaşılamaz."],
"Alkol sıcaklığının etkisini görmek için yalnız alkol sıcaklığı farklı, diğer bütün koşulları aynı olan iki tüp seçilmelidir. Tablodaki K ve L tüplerinde ikisinde de 100 g çilek ve 10 mL deterjanlı tuzlu su vardır; yalnız eklenen alkolün sıcaklığı farklıdır. M ve N gibi birden fazla değişkenin birlikte değiştiği tüplerle sonuç yorumlanamaz.","P23")
# 24
def _venn24(ax):
    ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.3,2.5); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(mp.Circle((-.95,0),1.95,fc="#d1c4e9",ec="#4527a0",alpha=.55,lw=1.5))
    ax.add_patch(mp.Circle((.95,0),1.95,fc="#ffe0b2",ec="#e65100",alpha=.55,lw=1.5))
    ax.text(-1.7,2.15,"Kromozom",ha="center",fontsize=10,weight="bold"); ax.text(1.7,2.15,"Nükleotid",ha="center",fontsize=10,weight="bold")
    for x,y,t in ((-1.95,.6,"I"),(-1.95,-.6,"II"),(0,.45,"III"),(1.95,.6,"IV"),(1.95,-.6,"V")): _no(ax,x,y,t,fs=10)
CIZ["P24"]=(_venn24,(4.4,3.0))
q("karsilastirma","görselli","zor",
"Kaan, kromozom ile nükleotidi karşılaştırmak için bir Venn şeması çiziyor ve şemadaki numaralı yerlere aşağıdaki bilgileri yazıyor:\nI. Hücre bölünürken mikroskopta belirgin görülür.\nII. Çok sayıda gen taşır.\nIII. Kalıtsal maddenin yapısında yer alır.\nIV. Fosfat, şeker ve bir organik bazdan oluşur.\nV. Bir canlıda sayısı türe özgüdür.\n\n**Kaan'ın şemasındaki bilgilerden hangisi yanlış yere yazılmıştır?**",
["V","I","III","IV"],
[None,"Kromozomlar bölünme sırasında kısalıp kalınlaştığı için belirgin görülür; I doğru yerdedir.",
 "Hem kromozom hem nükleotid kalıtsal maddenin parçasıdır; III ortak bölgede doğru yerdedir.",
 "Fosfat, şeker ve bazdan oluşmak yalnız nükleotide özgüdür; IV doğru yerdedir."],
"Şemanın sağ bölgesi yalnız nükleotide ait özellikleri içermelidir. V, \"bir canlıda sayısı türe özgüdür\" bilgisidir ve kromozoma aittir; örneğin insanın vücut hücrelerinde 46 kromozom bulunur. Nükleotidlerin ise tek bir hücrede bile sayısı çok fazladır ve dört çeşidi bütün canlılarda aynıdır. V, sol bölgeye taşınmalıdır.","P24")
# 25
CIZ["P25"]=zoom(["kromozom","dna","gen","nukleotid"],no=False,et=list("KLMN"),gen=(5.2,2.1))
q("dy_dizisi","görselli","kolay",
"Fen kitabındaki bir şemada kalıtsal yapılar K, L, M ve N harfleriyle gösterilmiş. Ecrin, şemaya bakarak aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendiriyor (M, L'nin kesikli çerçeveyle ayrılmış bölümüdür):\n• K'nin bir canlının vücut hücrelerindeki sayısı türe özgüdür.\n• L, iki zincirden oluşan bir moleküldür.\n• M, L'nin tamamıdır.\n• N'nin dört çeşidi vardır.\n\n**Ecrin'in bütün ifadeleri doğru değerlendirdiği sıralama hangisidir?**",
["D, D, Y, D","D, Y, Y, D","D, D, D, Y","Y, D, Y, D"],
[None,"L'nin iki zincirli olduğu şemadaki merdiven yapısından görülür; ikinci ifade doğrudur.",
 "M, L'nin çerçeveyle ayrılmış küçük bir bölümüdür (gen); tamamı değildir. Nükleotidlerin dört çeşidi vardır.",
 "K kromozomdur; kromozom sayısı türe özgü olduğu için ilk ifade doğrudur."],
"Şemada K kromozom, L çift zincirli DNA, M bu DNA'nın kesikli çerçeveyle ayrılmış bir bölümü yani gen, N ise tek bir nükleotiddir. Kromozom sayısı türe özgüdür (D), DNA iki zincirlidir (D), gen DNA'nın tamamı değil bir bölümüdür (Y), nükleotidin dört çeşidi vardır (D). C seçeneği geni DNA'nın tamamı sanan öğrencinin seçeceği sıralamadır.","P25")

# 26
q("model_benzetme","bağlam","kolay",
"Ceren, kalıtsal yapıları kitaplara benzetiyor: \"Nükleotidler alfabedeki harflere, genler cümlelere, DNA ise bütün bir kitaba benzer.\"\n\n**Ceren'in benzetmesine göre farklı canlıların farklı özelliklere sahip olması en çok neye benzer?**",
["Aynı harfler kullanılarak farklı cümleler kurulmasına","Her kitapta farklı bir alfabe kullanılmasına","Kitapların farklı renkte kâğıda basılmasına","Bütün kitapların aynı cümlelerden oluşmasına"],
[None,"Bütün canlılarda aynı dört çeşit nükleotid kullanılır; benzetmede alfabe değişmez.",
 "Kâğıdın rengi kitabın içeriğini değiştirmez; benzetmede bilgi harflerin sırasında saklıdır.",
 "Cümleler aynı olsaydı kitapların içeriği de aynı olurdu; bu, farklılığı değil benzerliği açıklar."],
"Benzetmede harfler nükleotidlere karşılık gelir ve bütün kitaplarda aynı alfabe kullanılır; bütün canlılarda da aynı dört çeşit nükleotid bulunur. Kitapları birbirinden ayıran, aynı harflerin farklı sıralarla dizilerek farklı cümleler oluşturmasıdır. Canlılar da genlerindeki nükleotid dizilişi farklı olduğu için farklı özellikler taşır; B seçeneği nükleotid çeşitlerinin canlıdan canlıya değiştiğini varsayar.")
# 27
GEM["P27"]=("""Two photographs side by side styled as a family photo album page, soft natural colours, clean illustration style. Photo 1: two girls of about twelve years old standing side by side in a park, smiling; they look exactly alike: the same face shape, the same curly dark brown hair, the same eye colour, the same height, wearing different coloured T-shirts (one red, one green). Photo 2: a brother and sister of about twelve and nine years old standing side by side in the same park; they clearly look different: the boy has straight light brown hair and a round face, the girl has dark curly hair and a long face, clearly different heights. No text, no numbers, no captions.""",["1. fotoğraf","2. fotoğraf"])
q("neden_sonuc","görselli","kolay",
"Eylül, aile albümündeki iki fotoğrafı arkadaşına gösteriyor. Fotoğraflardaki dört çocuk da aynı anne ve babanın çocuklarıdır.\n\n**1. fotoğraftaki kardeşlerin birbirine bu kadar çok benzemesinin en uygun açıklaması hangisidir?**",
["DNA'larındaki nükleotid dizilişinin aynı olması","Vücut hücrelerindeki kromozom sayısının aynı olması","Aynı evde aynı yiyeceklerle büyümüş olmaları","DNA'larının aynı dört çeşit nükleotidden oluşması"],
[None,"2. fotoğraftaki kardeşlerin de vücut hücrelerinde 46 kromozom vardır ama birbirlerine benzemezler.",
 "2. fotoğraftaki kardeşler de aynı evde büyümüştür; ortam bu kadar büyük bir benzerliği tek başına açıklamaz.",
 "Bütün insanların DNA'sı aynı dört çeşit nükleotidden oluşur; bu, iki fotoğraf arasındaki farkı açıklamaz."],
"1. fotoğraftaki kardeşler yüz biçimi, saç ve göz rengiyle neredeyse aynıdır; 2. fotoğraftaki kardeşler ise belirgin biçimde farklıdır. Dört çocuğun da kromozom sayısı (46) ve nükleotid çeşitleri aynı olduğundan bu özellikler farkı açıklayamaz. Özellikleri belirleyen, genlerdeki nükleotid dizilişidir; tek yumurta ikizlerinde bu diziliş aynıdır.","P27")
# 28
def _g28(ax):
    x=[1,2,3,5,8,10]; y=[38,30,22,10,3,1]
    ax.plot(x,y,"-o",c="#6a1b9a")
    for a,b in zip(x,y): ax.text(a+.15,b+1.2,str(b),fontsize=9)
    ax.set_xticks(x); ax.set_ylim(0,45); ax.set_xlabel("Kök ucundan uzaklık (mm)",fontsize=9.5); ax.set_ylabel("Kromozomları belirgin\nhücrelerin oranı (%)",fontsize=9.5)
    ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
CIZ["P28"]=(_g28,(5.4,3.0))
q("hipotez_sinama","grafikli","zor",
"Irmak, \"Soğan kökünde hücreler en çok kök ucunda bölünür.\" hipotezini sınamak istiyor. Kökün farklı uzaklıklarından aldığı örneklerde, kromozomları mikroskopta belirgin görülen hücrelerin oranını sayıp grafiğe dönüştürüyor.\n\n**Irmak'ın grafiği hipotezi için ne gösterir?**",
["Hipotezi destekler; kromozomların belirgin görüldüğü hücreler bölünen hücrelerdir ve oranları kök ucuna yakın yerde en yüksektir.",
 "Hipotezi çürütür; kök ucundan uzaklaştıkça hücrelerdeki DNA miktarı azalmaktadır.",
 "Hipotezi destekler; kök ucundan uzak hücrelerde DNA bulunmadığı için bu hücreler bölünemez.",
 "Hipotez hakkında bilgi vermez; kromozomların görünmesinin hücre bölünmesiyle ilgisi yoktur."],
[None,"Grafik DNA miktarını değil, kromozomları belirgin hücrelerin oranını gösterir; ayrıca bir bireyin vücut hücrelerindeki DNA aynıdır.",
 "Kök ucundan uzak hücrelerde de DNA vardır; yalnız paketlenmemiş, ince ve dağınık olduğu için kromozom olarak görülmez.",
 "Kromozomlar DNA'nın bölünme sırasında paketlenmesiyle belirginleşir; bu oran bölünen hücreleri gösterir."],
"Kromozomlar, hücre bölünmeye başlarken DNA'nın paketlenmesiyle belirgin hâle gelir; bu yüzden kromozomları görülen hücreler bölünmekte olan hücrelerdir. Grafikte bu oran kök ucundan 1 mm uzakta %38 iken 10 mm'de %1'e düşer. Veriler hipotezi destekler. C seçeneği sonucu doğru verse de gerekçesi yanlıştır; bölünmeyen hücrelerde de DNA bulunur.","P28")
# 29
def _acilim(ax):
    _krom(ax,.8,1.2,h=2.4,w=.42,fc="#b39ddb",ec="#311b92",bant=[(.7,"#c62828")],sent=.5)
    ax.plot([1.3,3.0],[1.2+.24,2.35],c="#999",lw=.8,ls="--"); ax.plot([1.3,3.0],[1.2+.0,.05],c="#999",lw=.8,ls="--")
    _lad(ax,3.4,1.2,"GTACCAGT",s=.42)
    ax.add_patch(mp.Rectangle((3.4+1*.42-.3,1.2-.62),4*.42+.05,1.24,fc="none",ec="#c62828",lw=1.8,ls="--",zorder=9))
    ax.add_patch(mp.Rectangle((3.4+6*.42-.3,1.2+.05),.44,.65,fc="none",ec="#1565c0",lw=1.8,zorder=9))
    _no(ax,.8,-.3,"1"); _no(ax,4.85,-.1,"2"); ax.plot([4.85,4.85],[.08,.4],c="#555",lw=.8); ax.plot([3.15,3.15,6.5,6.5],[.5,.4,.4,.5],c="#555",lw=1.2)
    _no(ax,4.2,2.25,"3"); ax.plot([4.2,4.2],[1.86,2.08],c="#555",lw=.8); _no(ax,5.95,2.25,"4"); ax.plot([5.95,5.95],[1.67,2.08],c="#555",lw=.8)
    ax.set_xlim(0,7.0); ax.set_ylim(-.6,2.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P29"]=(_acilim,(5.2,2.4))
q("kavram_iliskisi","görselli","kolay",
"Bir ders kitabında, bir kromozomun bir bölümü açılarak içindeki yapılar gösterilmiş ve dört yapı numaralandırılmış.\n\n**Kitaptaki şemada bezelye bitkisinin çiçek rengi gibi belirli bir özelliğini belirleyen yapı hangi numarayla gösterilmiştir?**",
["3","1","2","4"],
[None,"1 numaralı yapı kromozomdur; çok sayıda gen taşır, tek bir özelliği belirlemez.",
 "2 numaralı yapı DNA'nın tamamıdır; içinde çok sayıda gen bulunur.",
 "4 numaralı yapı tek bir nükleotiddir; bir özellik birçok nükleotidden oluşan bir bölümle belirlenir."],
"Şemada 1 kromozomu, 2 kromozomdan açılan çift zincirli DNA'yı, 3 DNA'nın kesikli kırmızı çerçeveyle ayrılmış bir bölümünü, 4 ise mavi çerçeve içindeki tek bir nükleotidi gösterir. Belirli bir özelliği belirleyen, DNA'nın birçok nükleotidden oluşan bölümü olan gendir (3). D seçeneği nükleotidi tek başına bir özelliği belirleyen birim sanan öğrencinin seçimidir.","P29")
# 30
q("karsit_ornek","bağlam","kolay",
"Kemal, bir horozun deri, kas ve karaciğer hücrelerindeki kromozomları sayan bir araştırma okuyor; üçünde de 78 kromozom var. Kemal buradan \"Horozun bütün hücrelerinde 78 kromozom bulunur.\" genellemesini çıkarıyor.\n\n**Bu genellemenin yanlış olduğunu göstermek için hangi hücrenin kromozomları sayılmalıdır?**",
["Sperm hücresinin","Kemik hücresinin","Sinir hücresinin","Böbrek hücresinin"],
[None,"Sert dokudaki hücrelerin farklı olacağını sanır; kemik hücresi de vücut hücresidir ve 78 kromozom taşır.",
 "Görevi farklı olan hücrenin kromozom sayısının da farklı olacağını sanır; sinir hücresinde de 78 kromozom vardır.",
 "Araştırmada adı geçmeyen her hücreyi karşı örnek sayar; böbrek hücresi de aynı sayıda kromozom taşıyan bir vücut hücresidir."],
"Bir genellemeyi çürütmek için ona uymayan tek bir örnek yeterlidir. Deri, kas, karaciğer, kemik, sinir ve böbrek hücreleri vücut hücresidir; hepsinde 78 kromozom vardır. Sperm ise üreme hücresidir ve vücut hücresindeki sayının yarısını, 39 kromozomu taşır. Kemal'in genellemesi yalnız vücut hücreleri için geçerlidir.",kurgu="KG10")
# 31
def _iki_tur(ax):
    A=[(-.5,.38,.5,"#7e57c2",0),(0,.38,.5,"#7e57c2",0),(.5,.38,.38,"#26a69a",0),(-.5,-.38,.38,"#26a69a",0),(0,-.38,.26,"#ef6c00",0),(.5,-.38,.26,"#ef6c00",0)]
    B=[(-.5,.38,.3,"#c2185b",0),(0,.38,.3,"#c2185b",0),(.5,.38,.55,"#1565c0",0),(-.5,-.38,.55,"#1565c0",0),(0,-.38,.42,"#558b2f",0),(.5,-.38,.42,"#558b2f",0)]
    for x0,L,et in ((1.3,A,"K canlısı"),(4.4,B,"L canlısı")):
        ax.add_patch(mp.Ellipse((x0,1),2.6,2.2,fc="#f1f8e9",ec="#2e7d32",lw=1.5))
        ax.add_patch(mp.Circle((x0,1),.95,fc="#ede7f6",ec="#4527a0",lw=1.2))
        for a,b,h,c,r in L: _krom(ax,x0+a,1+b,h=h,w=.12,fc=c,ec="#333")
        ax.text(x0,-.35,et,ha="center",fontsize=10,weight="bold")
    ax.set_xlim(-.1,5.8); ax.set_ylim(-.6,2.2); ax.set_aspect("equal"); ax.axis("off")
CIZ["P31"]=(_iki_tur,(5.2,2.2))
q("oncullu","öncüllü","zor",
"Bir araştırmacı, birbirinden çok farklı görünen iki canlının bölünmekte olan birer vücut hücresini mikroskopta inceleyip çekirdeklerindeki kromozomları çiziyor.\n\nI. İki canlının vücut hücrelerindeki kromozom sayısı eşittir.\nII. İki canlının kalıtsal özellikleri aynıdır.\nIII. İki canlının üreme hücrelerinde üçer kromozom bulunur.\n\n**Araştırmacının çizimlerine göre yukarıdakilerden hangileri söylenebilir?**",
ONC,["III de söylenebilir; üreme hücrelerinde vücut hücresindeki kromozomların yarısı bulunur.","Kromozom sayısının eşit olması, kalıtsal özelliklerin aynı olduğunu göstermez; II söylenemez.",None,"II söylenemez; ayrıca I çizimlerden doğrudan sayılarak görülür."],
"Çizimlerde K canlısının da L canlısının da çekirdeğinde 6 kromozom vardır; I doğrudur. Üreme hücrelerinde vücut hücrelerindeki kromozomların yarısı bulunduğu için iki canlının üreme hücrelerinde üçer kromozom olur; III doğrudur. Kromozomların biçimleri farklıdır ve üzerlerindeki genler türlere göre değiştiğinden, sayı eşitliği kalıtsal özelliklerin aynı olduğunu göstermez.","P31",sira=True,dogru="I ve III")
# 32
GEM["P32"]=("""Two transparent glass test tubes standing side by side in a white plastic rack on a laboratory table, clean textbook illustration, straight front view. Both tubes contain the same amount of pink strawberry liquid in the lower half and the same amount of clear alcohol layer on top. Tube 1 (left): at the border between the pink liquid and the clear alcohol layer there is a clearly visible white, cloudy, fluffy clump of thin threads floating, like cotton wool. Tube 2 (right): the border between the two layers is clean and sharp; there are no white threads at all. Everything else about the two tubes is identical. No text, no labels, no numbers.""",["1. tüp","2. tüp"])
q("deney_yorumlama","görselli","zor",
"Ömer, iki eşit çilek parçasını ayrı poşetlerde eziyor. Birinci poşete deterjanlı tuzlu su, ikinci poşete yalnızca tuzlu su ekliyor. Karışımları süzüp tüplere aldıktan sonra her iki tüpün üzerine eşit miktarda soğuk alkol döküyor ve tüpleri bir süre bekletiyor.\n\n**Ömer'in tüplerindeki sonuca göre en uygun açıklama aşağıdakilerden hangisidir?**",
["Deterjan hücre ve çekirdek zarlarını parçalayarak DNA'nın açığa çıkmasını sağlamıştır.",
 "Deterjan, çileğin içinde bulunmayan DNA'nın yeni baştan oluşmasını sağlamıştır.",
 "2. tüpteki çilek hücrelerinin çekirdeğinde hiç DNA bulunmamaktadır.",
 "Tuz DNA'yı parçalamış, deterjan da parçaları yeniden birleştirmiştir."],
[None,"DNA canlı hücrelerde zaten bulunur; deterjan yeni madde üretmez, yalnız DNA'nın hücreden çıkmasını sağlar.",
 "İki çilek parçası da aynı meyvedendir ve hücrelerinde DNA vardır; DNA hücrenin içinde kaldığı için görülmemiştir.",
 "İki tüpe de tuz eklenmiştir; tüpler arasındaki tek fark deterjandır."],
"İki tüp arasındaki tek fark deterjandır: 1. tüpte deterjan vardır ve iki katmanın sınırında beyaz iplikler toplanmıştır, 2. tüpte deterjan yoktur ve iplik görülmez. Deterjan hücre zarını ve çekirdek zarını parçalar; böylece DNA sıvıya geçer ve alkol eklenince toplanarak görünür olur. C seçeneği güçlü çeldiricidir ama 2. tüpte DNA yok değildir; hücrelerin içinde kaldığı için açığa çıkmamıştır.","P32")
# 33
q("karar_tercih","uzun şıklı","kolay",
"Sibirya'da çalışan araştırmacılar, binlerce yıl önce yaşamış bir mamutun genlerini incelemek istiyor. Müzedeki dört örnekten yalnız birini laboratuvara gönderebilecekler.\n\n**Araştırmacıların hangi örneği seçmesi en uygundur?**",
["Donmuş toprakta kalmış bir kas parçası; çünkü hücrelerinin çekirdeğindeki DNA soğukta korunmuş olabilir.","Çamurda kalmış bir ayak izi; çünkü izin biçimi mamutun bütün kalıtsal özelliklerini üzerinde taşır.","Mamutun yediği otların kalıntısı; çünkü canlının DNA'sı yediği besinlerin DNA'sıyla aynı olur.","Gerçek boyutta bir balmumu heykel; çünkü dış görünüşü aynı olan varlıkların genleri de aynıdır."],
[None,"Ayak izini kalıtsal madde sanır; izde mamuta ait hücre ve DNA bulunmaz, yalnız ayağın biçimi görülür.",
 "Besinin DNA'sının canlının DNA'sına dönüştüğünü sanır; otların hücrelerinde otun kendi genleri bulunur.",
 "Görünüş benzerliğini gen benzerliği sanır; balmumu heykelin hücresi, dolayısıyla DNA'sı yoktur."],
"Gen, DNA'nın bir bölümüdür ve DNA hücrelerin çekirdeğinde bulunur. Bu yüzden mamutun kendi hücrelerini taşıyan bir örnek gerekir. Kas parçası hücrelerden oluşur; donmuş toprak da bozulmayı yavaşlatır. Ayak izi ve heykelde hücre yoktur, ot kalıntısındaki hücreler ise mamuta değil bitkiye aittir.",kurgu="KG8")
# 34
GEM["P34"]=("""Two panels side by side, clean educational illustration on a plain light background. Panel 1: a very long, thin, single red wool thread lying loosely and tangled all over a large table top, spreading across almost the whole table; it is hard to see where it starts and ends. Panel 2: the same red thread neatly and tightly wound around a small wooden spool, forming a compact thick bundle that easily fits in one hand; a hand is picking the spool up. The thread colour and thickness are identical in both panels. No text, no numbers.""",["1","2"])
q("model_benzetme","görselli","orta",
"Bir öğretmen, hücre bölünmesi öncesinde kalıtsal maddede olan değişimi bir iplik ve makarayla anlatıyor. Önce ipliği masaya gelişigüzel yayıyor, sonra aynı ipliği makaraya sarıyor.\n\n**Öğretmenin 1. durumdan 2. duruma geçişle anlatmak istediği olay ve bu olayın yararı hangi seçenekte doğru verilmiştir?**",
["DNA'nın paketlenerek kromozom oluşturması; kalıtsal maddenin yeni hücrelere düzenli aktarılmasını kolaylaştırır.",
 "Nükleotidlerin birleşerek gen oluşturması; hücrenin daha çok gen taşımasını sağlar.",
 "DNA'nın kısalarak bilgi kaybetmesi; gereksiz genlerin hücreden atılmasını sağlar.",
 "Kromozomların çözülerek DNA'ya dönüşmesi; DNA'nın mikroskopta görülmesini sağlar."],
[None,"Makaraya sarılan iplik aynı ipliktir; yeni bir parça oluşmaz ve iplik uzamaz.",
 "İplik makaraya sarılınca kısalmaz ya da kopmaz; DNA paketlenirken de bilgi kaybolmaz.",
 "Benzetmede iplik dağınık hâlden toplu hâle geçer; kromozomun çözülmesi bunun tersidir."],
"1. durumda masaya yayılmış uzun iplik, bölünmeyen hücredeki ince ve dağınık DNA'yı; 2. durumda makaraya sarılmış toplu iplik, paketlenmiş DNA'yı yani kromozomu temsil eder. Paketlenme DNA'yı kısaltıp kalınlaştırır ama bilgi kaybı olmaz; böylece kalıtsal madde dolaşmadan yeni hücrelere aktarılabilir ve mikroskopta görülebilir. D seçeneği geçişin yönünü ters kurmuştur.","P34")
# 35
q("varsayim","bağlam","zor",
"Bir hücre bölünürken çekirdeğindeki DNA'nın yeni oluşan iki hücreye eksiksiz aktarılması gerekir. Normalde bu sırada DNA paketlenerek kromozomlar oluşur.\n\n**Bölünme sırasında DNA paketlenmeseydi aşağıdakilerden hangisinin olması beklenirdi?**",
["Uzun ve dağınık DNA molekülleri birbirine dolanabilir, yeni hücrelere düzenli aktarılamayabilirdi.",
 "DNA'daki nükleotid çeşitleri değişirdi.",
 "Hücrenin DNA'sı kendiliğinden ikiye katlanır, kromozom sayısı artardı.",
 "Yeni hücrelerde DNA'nın taşıdığı gen sayısı kesinlikle artardı."],
[None,"Paketlenme nükleotidlerin çeşidini değil, DNA'nın biçimini etkiler.",
 "Paketlenmenin olmaması DNA miktarını artırmaz; olası sorun DNA'nın düzensiz dağılmasıdır.",
 "Paketlenme gen sayısını değiştirmez; gen sayısı DNA'nın kendi yapısıyla ilgilidir."],
"DNA, bölünme öncesinde paketlenerek kısalır, kalınlaşır ve kromozomlar hâline gelir. Bu düzen sayesinde çok uzun DNA molekülleri birbirine dolanmadan yeni hücrelere eşit biçimde aktarılır. Paketlenme olmasaydı moleküller dolaşıp kopabilir ve yeni hücrelere eksik ya da fazla aktarılabilirdi. Diğer seçenekler paketlenmeyi nükleotid çeşidi ya da gen sayısını değiştiren bir olay gibi gösterir.")
# 36
CIZ["P36"]=tab(["Hücre","Çekirdek","Çekirdekteki\nkromozom sayısı"],[["Deri hücresi","Var","46"],["Kas hücresi","Var","46"],["Sperm hücresi","Var","23"],["Olgun alyuvar","Yok","Bulunmaz"]],gen=(5.0,2.2),sut=[.3,.22,.48])
q("oncullu","öncüllü","zor",
"Sağlık meslek lisesinde staj yapan Rana, bir erkek bireyden alınan dört hücre örneğiyle ilgili bilgileri tabloya yazıyor.\n\nI. Deri ve kas hücrelerinin DNA'sındaki nükleotid dizilişi aynıdır.\nII. Sperm hücresi, vücut hücrelerindeki kromozomların yarısını taşır.\nIII. Olgun alyuvarlar, bu kişinin DNA'sını incelemek için uygun örnektir.\n\n**Tablodaki bilgilere göre yukarıdakilerden hangileri doğrudur?**",
ONC,["II de doğrudur; spermde 23, vücut hücrelerinde 46 kromozom vardır.",None,"Olgun alyuvarda çekirdek yoktur ve DNA incelenemez; III yanlıştır.","I de doğrudur; aynı kişinin vücut hücreleri aynı DNA'yı taşır."],
"Deri ve kas hücreleri aynı kişinin vücut hücreleridir; ikisinde de 46 kromozom vardır ve aynı zigottan geldikleri için DNA dizilişleri aynıdır (I). Sperm hücresinde 23 kromozom bulunur; bu sayı vücut hücrelerindekinin yarısıdır (II). Tabloya göre olgun alyuvarın çekirdeği yoktur, kromozomu da bulunmaz; bu nedenle DNA incelemesi için uygun değildir (III yanlış).","P36",sira=True,dogru="I ve II")
# 37
GEM["P37"]=("""Three bead necklaces laid out straight and parallel, one above the other, on a white table, top view, clean illustration. Each necklace has exactly the same length and exactly 16 round beads of the same size. Only four bead colours are used: red, blue, green and yellow, and every necklace contains all four colours. Necklace 1 (top) colour order from left to right: red, blue, blue, green, yellow, red, green, green, blue, yellow, red, red, blue, green, yellow, yellow. Necklace 2 (middle): yellow, green, red, red, blue, yellow, blue, green, red, green, yellow, blue, blue, red, green, yellow. Necklace 3 (bottom): green, green, yellow, blue, red, blue, yellow, red, red, yellow, green, blue, green, red, blue, yellow. No text, no numbers.""",["1. kolye","2. kolye","3. kolye"])
q("gorus_degerlendirme","görselli","orta",
"Bir atölyede öğrenciler, aynı uzunlukta üç boncuk kolyeyi DNA'ya benzetiyor.\nDoruk: \"Kolyelerin hepsi aynı dört renk boncuktan yapılmış; onları farklı kılan boncukların diziliş sırası.\"\nAzra: \"Kolyeler farklı, çünkü her birinde farklı sayıda renk kullanılmış.\"\nFurkan: \"Dizilişleri farklı olsa da kolyeler eşit uzunlukta olduğu için aynı bilgiyi taşır.\"\n\n**Kolyeleri inceleyen öğretmen hangi öğrencinin görüşünü DNA için doğru bulur?**",
["Yalnız Doruk","Yalnız Azra","Doruk ve Furkan","Azra ve Furkan"],
[None,"Kolyelerin üçünde de kırmızı, mavi, yeşil ve sarı boncuk vardır; renk sayısı aynıdır.",
 "Furkan yanılıyor: bilgi uzunlukta değil diziliş sırasında saklıdır; aynı uzunluktaki farklı diziler farklı bilgi taşır.",
 "Azra renk sayısının farklı olduğunu söyler ama kolyelerde aynı dört renk vardır; Furkan da uzunluğu bilgiyle karıştırır."],
"Üç kolye de aynı uzunlukta ve aynı dört renkten boncuklarla yapılmıştır; farklı olan yalnız boncukların sırasıdır. DNA'da da bütün canlılarda aynı dört çeşit nükleotid bulunur ve genlerin taşıdığı bilgi nükleotidlerin diziliş sırasından gelir. Doruk'un görüşü bu nedenle doğrudur; Furkan, eşit uzunluktaki iki DNA parçasının farklı bilgi taşıyabileceğini gözden kaçırır.","P37")
# 38
q("hata_bulma","bağlam","zor",
"Berra'nın proje raporundan alınan paragraf şöyledir:\n(1) DNA, hücrenin çekirdeğinde bulunan ve kalıtsal bilgiyi taşıyan moleküldür. (2) DNA'nın yapı birimi olan nükleotidler fosfat, şeker ve organik bazdan oluşur. (3) Farklı canlı türlerinin DNA'larında farklı çeşitlerde nükleotidler bulunur. (4) Hücre bölünürken DNA paketlenerek kromozomları oluşturur.\n\n**Berra'nın paragrafındaki bilimsel hata hangi numaralı cümlededir?**",
["3","1","2","4"],
[None,"DNA çekirdekte bulunur ve kalıtsal bilgiyi taşır; cümle doğrudur.",
 "Nükleotidin yapısı doğru verilmiştir.",
 "Bölünme sırasında DNA'nın paketlenip kromozom oluşturması doğru bir bilgidir."],
"Bütün canlıların DNA'sında aynı dört çeşit nükleotid (adenin, timin, guanin ve sitozin taşıyan) bulunur. Türleri birbirinden ayıran nükleotid çeşidi değil, nükleotidlerin sayısı ve diziliş sırasıdır. Bu nedenle 3. cümle hatalıdır; \"Farklı canlı türlerinin DNA'larında nükleotidlerin diziliş sırası farklıdır.\" biçiminde düzeltilmelidir.")

# 39
CIZ["P39"]=tab(["Yapı","Fosfat, şeker ve\nbir bazdan oluşur","Nükleotidler\niçerir","Proteinlerle\npaketlenmiştir","Belirli bir özelliği\nbelirler"],
 [["K","✗","✓","✗","✗"],["L","✗","✓","✓","✗"],["M","✓","✗","✗","✗"],["N","✗","✓","✗","✓"]],gen=(6,2.4),fs=9,sut=[.1,.24,.2,.22,.24])
q("karsilastirma","tablolu","orta",
"Fen bilimleri öğretmeni, DNA, gen, kromozom ve nükleotid kavramlarını K, L, M ve N harfleriyle gizleyip özelliklerini bir tabloda işaretliyor. Öğrencilerden harflerin hangi kavramı gösterdiğini bulmalarını istiyor.\n\n**Tabloya göre K, L, M ve N sırasıyla hangi kavramlardır?**",
["DNA – Kromozom – Nükleotid – Gen","Gen – Kromozom – Nükleotid – DNA","DNA – Gen – Nükleotid – Kromozom","Kromozom – DNA – Gen – Nükleotid"],
[None,"K belirli bir özelliği belirlemez; bu özelliği taşıyan N'dir. K ile N yer değiştirmiştir.",
 "Proteinlerle paketlenmiş olan L'dir; paketlenmiş yapı kromozomdur, gen değil.",
 "M'nin tek bir fosfat, şeker ve bazdan oluştuğu işaretlenmiştir; bu özellik nükleotide aittir."],
"Tabloda yalnız M fosfat, şeker ve bir bazdan oluşur; M nükleotiddir. L nükleotid içerir ve proteinlerle paketlenmiştir; L kromozomdur. N nükleotid içerir ve belirli bir özelliği belirler; N gendir. Geriye kalan K, nükleotid içeren ama paketlenmemiş ve tek bir özellikle sınırlı olmayan DNA'dır. B seçeneği DNA ile geni karıştırır.","P39")
# 40
q("neden_sonuc","bağlam","kolay",
"İsviçreli bilim insanı Friedrich Miescher, 1869 yılında beyaz kan hücrelerinin çekirdeklerinden daha önce bilinmeyen bir madde elde etti. Bu maddeye Latince \"çekirdek\" anlamına gelen \"nucleus\" sözcüğünden türetilen \"nüklein\" adını verdi. Bugün bu maddenin DNA olduğu bilinmektedir.\n\n**Miescher'in maddeye bu adı vermesinin nedeni aşağıdakilerden hangisidir?**",
["Maddeyi hücrelerin çekirdeğinden elde etmiş olması","Maddenin dört çeşit nükleotidden oluştuğunu bulması","Maddenin kromozomları oluşturduğunu göstermesi","Maddenin yalnızca kan hücrelerinde bulunduğunu düşünmesi"],
[None,"Metinde Miescher'in nükleotidleri bulduğu söylenmez; ad, maddenin elde edildiği yeri anlatır.",
 "Miescher maddenin hücredeki yerini bulmuştur; kromozomlarla ilişkisi sonraki çalışmalarla anlaşılmıştır.",
 "Metne göre ad, kan hücresinden değil \"çekirdek\" anlamındaki sözcükten türetilmiştir."],
"Metinde maddenin hücre çekirdeklerinden elde edildiği ve adının \"çekirdek\" anlamındaki \"nucleus\" sözcüğünden türetildiği açıkça belirtilir. Adlandırma, maddenin bulunduğu yeri gösterir. DNA'nın açık adı olan \"deoksiribonükleik asit\" içindeki \"nükleik\" sözcüğü de bu kökten gelir. Diğer seçenekler metinde yer almayan sonraki buluşları Miescher'e yükler.")
# 41
def _modeller(ax):
    M=[("1",["f","s","A"]),("2",["f","s","G"]),("3",["s","s","T"]),("4",["f","s","C"])]
    for k,(et,p) in enumerate(M):
        x0=k*3.0; y=0
        a,b,c=p
        ax.plot([x0+.3,x0+1.2],[y,y],c=ESKI,lw=2,zorder=2); ax.plot([x0+1.2,x0+1.65],[y,y],c=ESKI,lw=2,zorder=2)
        (_fosfat(ax,x0+.3,y,.22) if a=="f" else _seker(ax,x0+.3,y,.3))
        _seker(ax,x0+1.2,y,.33)
        ax.add_patch(mp.Rectangle((x0+1.65,y-.25),.75,.5,fc=BR[c],ec="#333",lw=1.1,zorder=3)); ax.text(x0+2.02,y,c,ha="center",va="center",fontsize=10,weight="bold",zorder=5)
        _no(ax,x0+1.3,-.8,et)
    _fosfat(ax,.4,-1.55,.16); ax.text(.7,-1.55,"Fosfat",va="center",fontsize=9); _seker(ax,3.4,-1.55,.22); ax.text(3.75,-1.55,"Şeker",va="center",fontsize=9)
    ax.add_patch(mp.Rectangle((6.2,-1.72),.5,.34,fc="#eee",ec="#333")); ax.text(6.85,-1.55,"Organik baz",va="center",fontsize=9)
    ax.set_xlim(-.2,11.8); ax.set_ylim(-1.95,.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P41"]=(_modeller,(6.0,1.6))
q("olumsuz_kok","görselli","kolay",
"Sınıfta dört grup, DNA'yı oluşturan nükleotidlerden birer tane modelliyor. Gruplar modellerini hazırlarken aynı renk ve biçim kurallarını kullanıyor.\n\n**Grupların modellerinden hangisi DNA'daki bir nükleotidi <u>doğru göstermez</u>?**",
["3","1","2","4"],
[None,"1. modelde fosfat, şeker ve adenin bazı vardır; doğru bir nükleotid modelidir.",
 "2. modelde fosfat, şeker ve guanin bazı vardır; doğru bir nükleotid modelidir.",
 "4. modelde fosfat, şeker ve sitozin bazı vardır; doğru bir nükleotid modelidir."],
"Bir nükleotid bir fosfat, bir şeker ve bir organik bazdan oluşur. 1, 2 ve 4. modellerde bu üç parça da vardır; yalnız bazları farklıdır. 3. modelde fosfat yerine ikinci bir şeker kullanılmıştır; fosfatı olmadığı için bir nükleotidi doğru göstermez. Bazının timin olması ise sorun değildir, çünkü timin DNA'da bulunan dört bazdan biridir.","P41")
# 42
q("deney_tasarimi","bağlam","orta",
"Ali, \"Soğan kökündeki hücreler günün hangi saatlerinde daha çok bölünür?\" sorusunu araştırıyor. Elinde aynı ortamda köklendirilmiş özdeş soğanlar, boya ve mikroskop var.\n\n**Ali'nin sorusuna cevap bulabilmesi için hangi planı uygulaması gerekir?**",
["Üç saatte bir kök ucundan örnek alıp kromozomları belirgin hücrelerin oranını bulmak","Üç saatte bir kök ucundan örnek alıp hücrelerde DNA bulunup bulunmadığına bakmak","Yalnız öğle saatinde çok sayıda kökten örnek alıp kromozomları belirgin hücreleri saymak","Her saatte başka bir bitki türünden örnek alıp kromozomları belirgin hücreleri saymak"],
[None,"DNA'nın yalnız bölünen hücrede bulunduğunu sanır; DNA her saatte bütün kök hücrelerinde vardır, ölçüm fark göstermez.",
 "Örnek sayısını artırmayı yeterli sanır; saat değiştirilmediği için günün saatleri karşılaştırılamaz.",
 "Saatle birlikte bitki türünü de değiştirir; farkın hangisinden kaynaklandığı anlaşılamaz."],
"Araştırılan etken günün saatidir; bu yüzden örnekler farklı saatlerde ama aynı tür ve aynı ortamdaki köklerden alınmalıdır. Bölünen hücre, DNA'sı paketlenip kromozomları belirginleşmiş hücredir; bu hücrelerin oranı bölünmenin ölçüsüdür. DNA'nın varlığına bakmak işe yaramaz, çünkü bölünmeyen hücrelerde de DNA vardır.",kurgu="KG11")
# 43
q("varsayim","bağlam","orta",
"Arkeologlar 5000 yıllık bir mezarda iki iskelet buluyor ve bunların kardeş olabileceğini düşünüyor. Genetik uzmanı, iki iskeletin kemik hücrelerinden DNA elde edip nükleotid dizilişlerini karşılaştırıyor.\n\n**Uzmanın bu karşılaştırmayla akrabalığı araştırabilmesi hangi bilgiye dayanır?**",
["Yakın akrabaların DNA'sındaki nükleotid dizilişleri birbirine daha çok benzer.","Yakın akrabaların vücut hücrelerindeki kromozom sayısı öteki insanlardan farklıdır.","Yalnız yakın akrabaların DNA'sında aynı dört çeşit nükleotid bulunur.","Kemik hücreleri vücudun öteki hücrelerinden farklı bir DNA taşır."],
[None,"Kromozom sayısının ailelere göre değiştiğini sanır; bütün insanların vücut hücrelerinde 46 kromozom vardır.",
 "Nükleotid çeşidini aileye özgü sanır; aynı dört çeşit bütün canlılarda bulunduğu için akrabalığı göstermez.",
 "Hücrenin görevi değişince DNA'sının da değiştiğini sanır; bir insanın vücut hücrelerinin DNA'sı aynıdır."],
"Kardeşler genlerini aynı anne ve babadan alır; bu nedenle nükleotid dizilişleri, akraba olmayan iki insanınkinden daha çok benzer. Kromozom sayısı ve nükleotid çeşidi bütün insanlarda aynı olduğu için akrabalığı ayırt etmez. Kemik hücresinin DNA'sı da kişinin öteki vücut hücrelerindekiyle aynıdır.",kurgu="KG9")
# 44
GEM["P44"]=("""Four panels side by side forming an analogy sequence, clean educational illustration, plain light background, all made of ONE single-colour plain blue wool yarn (the same blue everywhere, no other yarn colours). Panel 1: an extreme close-up of one single knitted loop (stitch) of blue yarn. Panel 2: a blue knitted scarf lying flat; one short section in the middle of the scarf has a different knitting texture (a raised cable pattern band), while the rest is plain knit, all in the same blue colour. Panel 3: a very long blue yarn strand unwound and laid in loose wavy lines across a table. Panel 4: the same blue yarn tightly wound into a compact round yarn ball. No text, no numbers.""",["1","2","3","4"])
q("model_benzetme","görselli","zor",
"Hande, kalıtsal yapıları tek renk yünle anlatan bir afiş hazırlıyor. Afişte 1. resim nükleotide, 2. resimdeki desenli bölüm gene, 3. resim DNA'ya, 4. resim kromozoma karşılık geliyor.\n\n**Hande'nin benzetmesinin kalıtsal yapıları açıklamakta yetersiz kaldığı yön hangisidir?**",
["Bütün ilmekler aynı iplikten ve aynı renktedir; oysa nükleotidler taşıdıkları baza göre dört çeşittir.",
 "Yumak, ipliğin sıkıca sarılmış hâlidir; oysa kromozom DNA'nın paketlenmiş hâli değildir.",
 "Desenli bölüm atkının yalnız bir kısmıdır; oysa gen DNA'nın tamamıdır.",
 "İplik tek ve uzun bir parçadır; oysa DNA nükleotidlerin art arda dizilmesiyle oluşmaz."],
[None,"Kromozom gerçekten DNA'nın paketlenmiş hâlidir; benzetmenin bu yönü başarılıdır.",
 "Gen DNA'nın bir bölümüdür; desenli bölümün atkının bir kısmı olması benzetmenin doğru yönüdür.",
 "DNA nükleotidlerin art arda dizilmesiyle oluşur; uzun iplik bu yönü doğru temsil eder."],
"Afişteki benzetmenin çoğu yönü yerindedir: tek ilmek en küçük birime, desenli bölüm atkının bir parçası olan gene, uzun iplik DNA'ya, sıkıca sarılmış yumak paketlenmiş DNA'ya yani kromozoma benzer. Ancak resimlerdeki bütün ilmekler aynı mavi iplikten yapılmıştır. Nükleotidler ise adenin, timin, guanin ya da sitozin taşıdıkları için dört çeşittir ve genlerin bilgisi bu çeşitlerin sırasından gelir; tek renk iplik bunu gösteremez.","P44")
# 45
def _karyo(ax):
    L=[(1.6,"#7e57c2"),(1.3,"#26a69a"),(1.0,"#ef6c00"),(.45,"#c2185b")]
    for k,(h,c) in enumerate(L):
        for j in range(2): _krom(ax,k*1.6+j*.55,0,h=h,w=.2,fc=c,ec="#333",sent=.5)
    ax.text(2.8,-1.25,"Sirke sineği vücut hücresindeki kromozomlar (eşleri yan yana dizilmiş)",ha="center",fontsize=9)
    ax.set_xlim(-.4,6.0); ax.set_ylim(-1.45,1.0); ax.set_aspect("equal"); ax.axis("off")
CIZ["P45"]=(_karyo,(5.4,2.2))
q("kavram_iliskisi","görselli","kolay",
"Genetik laboratuvarında çalışan bir teknisyen, sirke sineğinin bir vücut hücresindeki kromozomların fotoğrafını çekiyor ve kromozomları eşleriyle yan yana diziyor.\n\n**Teknisyenin dizdiği kromozomlara göre sirke sineğinin bir üreme hücresinde kaç kromozom bulunur?**",
["4","8","2","16"],
[None,"8, vücut hücresindeki kromozom sayısıdır; üreme hücresinde bunun yarısı bulunur.",
 "Dört çift kromozomun her çiftinden bir tane üreme hücresine geçer; 2 kromozom eksik sayımdır.",
 "Üreme hücresinde kromozom sayısı vücut hücresindekinin iki katı değil, yarısıdır."],
"Dizilimde dört çift, yani toplam 8 kromozom vardır; bu, sirke sineğinin vücut hücrelerindeki kromozom sayısıdır. Üreme hücrelerinde her çiftten bir kromozom bulunduğu için sayı yarıya iner ve 4 olur. B seçeneğini işaretleyen öğrenci vücut hücresi ile üreme hücresini ayırt etmemiştir.","P45")
# 46
q("dy_dizisi","bağlam","orta",
"Kalıtsal yapılarla ilgili bir çalışma kâğıdında dört ifade bulunuyor:\n• Nükleotidler taşıdıkları bazın adıyla adlandırılır.\n• Bir gen, bütün canlılarda aynı nükleotid dizilişine sahiptir.\n• Bütün canlıların DNA'sında aynı dört çeşit nükleotid bulunur.\n• Kromozomlar, DNA'nın paketlenmiş hâlidir.\n\n**İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak işaretlendiğinde hangi sıralama elde edilir?**",
["D, Y, D, D","D, D, D, D","Y, Y, D, D","D, Y, Y, D"],
[None,"Genlerin nükleotid dizilişi canlıdan canlıya farklıdır; ikinci ifade yanlıştır.",
 "Nükleotidler adenin, timin, guanin ve sitozin bazlarına göre adlandırılır; ilk ifade doğrudur.",
 "Dört çeşit nükleotid bütün canlılarda ortaktır; üçüncü ifade doğrudur."],
"Nükleotidler adenin nükleotidi, timin nükleotidi gibi bazlarına göre adlandırılır (D). Genlerin dizilişi canlıdan canlıya, hatta aynı türün bireyleri arasında farklıdır (Y). Bütün canlılarda aynı dört çeşit nükleotid bulunur (D) ve kromozom DNA'nın paketlenmiş hâlidir (D). D seçeneği, nükleotid çeşitlerinin türlere göre değiştiğini sanan öğrencinin seçimidir.")
# 47
def _yosun(ax):
    def bitki(x,sapka,cekirdek=True,sap=2.0,ust=True):
        ax.plot([x,x],[0,sap],c="#558b2f",lw=4)
        ax.add_patch(mp.Ellipse((x,-.05),.55,.3,fc="#aed581",ec="#33691e",lw=1.2))
        if cekirdek: ax.add_patch(mp.Circle((x,-.05),.08,fc="#4527a0"))
        if ust and sapka=="yuvarlak": ax.add_patch(mp.Ellipse((x,sap+.12),1.1,.3,fc="#9ccc65",ec="#33691e",lw=1.2))
        if ust and sapka=="dilimli":
            for a in np.linspace(-.5,.5,6): ax.add_patch(mp.Ellipse((x+a*.9,sap+.12),.2,.42,angle=a*40,fc="#9ccc65",ec="#33691e",lw=1))
    bitki(.8,"yuvarlak"); ax.text(.8,-.55,"K türü",ha="center",fontsize=9.5,weight="bold")
    bitki(2.6,"dilimli"); ax.text(2.6,-.55,"L türü",ha="center",fontsize=9.5,weight="bold")
    ax.plot([3.55,3.55],[-.6,2.6],c="#bbb",lw=1)
    bitki(4.6,None,ust=False,sap=.0)
    ax.plot([4.6,4.6],[.15,1.6],c="#7cb342",lw=4); ax.add_patch(mp.Rectangle((4.4,.1),.4,.1,fc="#fff",ec="none"))
    ax.annotate("K'nin sap parçası",(4.68,1.2),(5.1,1.9),fontsize=8.5,arrowprops=dict(arrowstyle="-",lw=.8))
    ax.annotate("L'nin çekirdekli\ntaban parçası",(4.75,-.05),(5.1,.35),fontsize=8.5,arrowprops=dict(arrowstyle="-",lw=.8))
    _ok(ax,(6.35,1),(6.95,1)); ax.text(6.65,1.3,"birkaç\nhafta",ha="center",fontsize=8.5)
    bitki(7.9,"dilimli"); ax.text(7.9,-.55,"Yeni oluşan şapka",ha="center",fontsize=9.5,weight="bold")
    ax.text(4.6,-.55,"Birleştirme",ha="center",fontsize=9.5,weight="bold")
    ax.add_patch(mp.Circle((.2,2.65),.08,fc="#4527a0")); ax.text(.35,2.65,"Çekirdek",va="center",fontsize=9)
    ax.set_xlim(0,8.8); ax.set_ylim(-.8,2.85); ax.set_aspect("equal"); ax.axis("off")
CIZ["P47"]=(_yosun,(6.0,2.6))
q("hipotez_sinama","görselli","zor",
"Bazı deniz yosunları tek hücreden oluşur ve şapkalı bir mantara benzer; hücrenin çekirdeği tabandadır. Bir bilim insanı, şapka biçimleri farklı K ve L türlerini kullanarak bir deney yapıyor: K'nin şapkası ve tabanı kesilmiş sap parçasını, L'nin çekirdekli taban parçasına birleştiriyor ve yeni oluşan şapkayı gözlüyor.\n\n**Deneyin sonucu, \"Şapkanın biçimini belirleyen kalıtsal bilgi hücre çekirdeğindedir.\" hipotezi için ne gösterir?**",
["Destekler; yeni şapka, çekirdeği veren L türünün şapkasına benzemektedir.",
 "Çürütür; yeni şapka, sap parçasını veren K türünün şapkasına benzemektedir.",
 "Destekler; yeni şapka iki türün şapkasından da farklı yeni bir biçimdedir.",
 "Bilgi vermez; çünkü deneyde çekirdek kullanılmamıştır."],
[None,"Şemada yeni şapka dilimlidir; K türünün yuvarlak şapkasına değil, L türünün şapkasına benzer.",
 "Yeni şapka L'nin dilimli şapkasıyla aynı biçimdedir; yeni bir biçim ortaya çıkmamıştır.",
 "Birleştirilen taban parçası L'nin çekirdeğini içerir; deneyin temel değişkeni çekirdektir."],
"Şemada K türünün şapkası yuvarlak, L türününki dilimlidir. K'nin sap parçası L'nin çekirdekli tabanıyla birleştirildiğinde birkaç hafta sonra dilimli bir şapka oluşmuştur. Yeni şapka sapı veren türe değil, çekirdeği veren türe benzediği için şapka biçimini belirleyen kalıtsal bilginin çekirdekte, yani DNA'da bulunduğu hipotezi desteklenir.","P47")
# 48
q("gorus_degerlendirme","bağlam","orta",
"Fen dersinde öğrenciler gen ile DNA arasındaki ilişkiyi tartışıyor.\nBora: \"Bir canlının bütün genleri tek bir kromozomda toplanmıştır.\"\nSude: \"Gen, DNA'nın belirli bir özelliği belirleyen bölümüdür; bir DNA molekülünde çok sayıda gen vardır.\"\nOğuz: \"Bir canlının kromozom sayısı arttıkça gen sayısı da mutlaka artar.\"\n\n**Hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
["Yalnız Sude","Yalnız Bora","Sude ve Oğuz","Bora ve Sude"],
[None,"Genler bir canlının bütün kromozomlarına dağılmıştır; her kromozom çok sayıda gen taşır.",
 "Oğuz yanılır; örneğin pirincin kromozom sayısı köpekten azdır ama gen sayısı daha fazladır.",
 "Bora yanılır; genler tek bir kromozomda değil, bütün kromozomlarda bulunur."],
"Gen, DNA'nın belirli bir özelliği belirleyen bölümüdür ve her DNA molekülü çok sayıda gen taşır; Sude haklıdır. Bir canlının genleri bütün kromozomlarına dağılmıştır, bu yüzden Bora'nın görüşü yanlıştır. Kromozom sayısı ile gen sayısı arasında da doğru orantı yoktur; daha az kromozomu olan bir canlı daha çok gen taşıyabilir.")
# 49
def _afis(ax):
    S=[["Nükleotid","Gen","DNA","Kromozom"],["Gen","Nükleotid","DNA","Kromozom"],["Nükleotid","DNA","Gen","Kromozom"],["Nükleotid","Gen","Kromozom","DNA"]]
    for k,L in enumerate(S):
        x=k*2.6+1
        ax.add_patch(mp.FancyBboxPatch((x-1.15,-.35),2.3,5.0,boxstyle="round,pad=.05",fc="#fafafa",ec="#90a4ae"))
        for i,t in enumerate(L):
            y=.2+i*1.3; _kutu(ax,x,y,t,fc="#e8f5e9",ec="#2e7d32",fs=9.5)
            if i<3: _ok(ax,(x,y+.3),(x,y+1.0))
        _no(ax,x,-.8,str(k+1))
    ax.text(5.1,5.05,"Ok: \"…in yapısına katılır\"",ha="center",fontsize=9,style="italic")
    ax.set_xlim(-.3,10.6); ax.set_ylim(-1.15,5.3); ax.set_aspect("equal"); ax.axis("off")
CIZ["P49"]=(_afis,(5.4,3.0))
q("karar_tercih","görselli","orta",
"Okulun bilim haftası için dört grup, kalıtsal yapılar arasındaki ilişkiyi gösteren birer afiş hazırlamış. Bütün afişlerde ok, \"…in yapısına katılır\" anlamında kullanılmış. Jüri, sergi için bilimsel olarak doğru olan afişi seçecek.\n\n**Jürinin seçmesi gereken afiş hangisidir?**",
["1","2","3","4"],
[None,"2. afişte gen nükleotidin yapısına katılıyormuş gibi gösterilmiştir; oysa gen nükleotidlerden oluşur.",
 "3. afişte DNA genin yapısına katılıyormuş gibi gösterilmiştir; oysa gen DNA'nın bir bölümüdür.",
 "4. afişte kromozom DNA'nın yapısına katılıyormuş gibi gösterilmiştir; oysa kromozom DNA'nın paketlenmiş hâlidir."],
"Doğru ilişkide nükleotidler genlerin, genler DNA'nın, DNA da kromozomun yapısına katılır. Bu sıralama yalnız 1. afişte vardır. 3. afiş en güçlü çeldiricidir; nükleotid ve kromozomu doğru yerlere koyar ama DNA ile geni ters sıralar. Oysa bir DNA molekülü çok sayıda gen içerir, gen DNA'yı içermez.","P49")
# 50
def _p73(ax):
    x=np.arange(4); K=[30,20,25,25]
    for j,(ad,c) in enumerate((("K geni","#5c6bc0"),("L geni","#ffb74d"))):
        ax.bar(x+(j-.5)*.36,K,.34,color=c,ec="#222",label=ad)
        for i,v in enumerate(K): ax.text(i+(j-.5)*.36,v+.6,str(v),ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(["Adenin","Timin","Guanin","Sitozin"]); ax.set_ylim(0,40); ax.set_ylabel("Bir zincirdeki\nnükleotid sayısı"); ax.legend(fontsize=9,ncol=2,loc="upper right"); ax.spines[["top","right"]].set_visible(False)
CIZ["P73"]=(_p73,(5.4,2.8))
q("karsilastirma","grafikli","orta",
"Bir araştırmacı, iki genin birer zincirindeki nükleotidleri çeşitlerine göre sayıp grafik çiziyor. Grafiğe bakan asistanı, \"Bu iki gen aynı bilgiyi taşıyor.\" diyor.\n\n**Asistanın yargısıyla ilgili hangi değerlendirme doğrudur?**",
["Kesin değildir; sayılar eşit olsa da nükleotidlerin diziliş sırası farklı olabilir.","Doğrudur; aynı çeşitten eşit sayıda nükleotid taşıyan genlerin bilgisi aynıdır.","Doğrudur; iki gende de dört çeşit nükleotidin bulunması aynı bilgi için yeterlidir.","Yanlıştır; grafikteki iki genin nükleotid çeşitleri birbirinden farklıdır."],
[None,"Bilginin nükleotid sayısında saklı olduğunu sanır; aynı harflerle farklı sözcükler yazılabildiği gibi sıra değişince bilgi de değişir.",
 "Dört çeşidin bulunmasını ayırt edici sanır; bütün genler aynı dört çeşit nükleotidden oluşur.",
 "Yargıya karşı çıkar ama grafiği yanlış okur; iki gende de adenin, timin, guanin ve sitozin bulunur."],
"Grafikte iki genin de 30 adenin, 20 timin, 25 guanin ve 25 sitozin nükleotidi taşıdığı görülür. Ancak genin bilgisi nükleotidlerin sayısından değil diziliş sırasından gelir. Örneğin ATG ile GTA aynı nükleotidlerden oluşur ama dizilişleri farklıdır. Grafik sıra hakkında bilgi vermediği için yargı kesin sayılamaz.","P73",kurgu="KG9",islev="Öğrenci iki gendeki nükleotid sayılarının eşit olduğu bilgisini yalnız görselden alır.")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: materials neatly laid out on a white school laboratory table, seen from slightly above, clean textbook illustration. From left to right: three ripe red strawberries on a small plate; a clear zip-lock plastic bag; a small bottle of transparent dish soap; a small open bowl of table salt with a teaspoon; a measuring cylinder with water; a coffee filter paper inside a small plastic funnel; an empty clear test tube in a rack; a small bottle of alcohol standing in a bowl of ice cubes; a thin wooden stick. Nothing else on the table. No people, no text, no labels, no numbers.""",[])
o("deney_tasarimi","orta",
"Fen kulübündeki öğrenciler, masaya konan malzemelerle çilek hücrelerindeki DNA'yı gözle görülür hâle getirmek istiyor.",
[("Malzemeleri kullanarak DNA'yı elde etmek için izlenecek adımları sırasıyla yazınız.","1) Çilekleri poşete koyup ezmek. 2) Suya deterjan ve tuz ekleyip karışımı poşete dökmek, karıştırmak. 3) Karışımı huni ve süzgeç kâğıdından tüpe süzmek. 4) Tüpün kenarından yavaşça buzlu alkol eklemek. 5) İki katmanın sınırında toplanan beyaz iplikleri çubukla almak.",3,
  "Ezme, deterjanlı tuzlu suyla karıştırma, süzme ve soğuk alkol ekleme adımlarından en az üçünü doğru sırayla yazan cevap 2 puan; alkolün süzmeden önce eklendiği ya da yalnız iki adımın verildiği cevap 1 puan."),
 ("Deterjanın bu deneydeki görevini açıklayınız.","Deterjan, hücre zarını ve çekirdek zarını parçalayarak çekirdekteki DNA'nın sıvıya geçmesini sağlar.",2,
  "\"Hücreyi parçalar\" deyip çekirdek zarına ya da DNA'nın açığa çıkmasına değinmeyen cevap 1 puan."),
 ("Tüpte toplanan beyaz ipliklerin tek bir DNA molekülü olup olmadığını gerekçesiyle belirleyiniz.","Ezilen çilekte çok sayıda hücre vardır; görülen iplikler bu hücrelerden çıkan milyonlarca DNA molekülünün bir araya toplanmasıyla oluşur. Tek bir DNA molekülü çıplak gözle görülemez.",2,
  "Yalnız \"çok küçük olduğu için tek DNA görülmez\" diyen ya da yalnız \"çok sayıda hücre vardır\" diyen cevap 1 puan.")],"P51")
# O2 — model tasarlatan
GEM["P52"]=("""One panel: craft materials spread on a wooden classroom table, top view, clean illustration. A pile of white pipe cleaners; a pile of brown pipe cleaners; a small bowl of purple round beads; a small bowl of orange pentagon-shaped beads; four small bowls of short straw pieces in four colours (red, blue, green, yellow); a roll of sticky tape; several empty thread spools; a pair of scissors. No people, no text, no numbers.""",[])
o("model_tasarimi","zor",
"Arel, masadaki malzemelerle nükleotid, gen, DNA ve kromozom arasındaki ilişkiyi gösteren tek bir model yapacak.",
[("Modelinde nükleotidi hangi malzemelerle nasıl göstereceğini yazınız.","Bir mor boncuk (fosfat), bir turuncu beşgen boncuk (şeker) ve bir renkli pipet parçası (organik baz) birbirine bağlanarak bir nükleotid yapılır; dört renk pipet dört çeşit nükleotidi gösterir.",2,
  "Üç parçayı doğru eşleştirip dört renk pipetin dört çeşit nükleotidi gösterdiğini belirtmeyen cevap 1 puan."),
 ("Modelde DNA'yı ve geni nasıl göstereceğini açıklayınız.","Nükleotidler iki tüylü tel boyunca art arda dizilip karşılıklı pipetler eşleştirilerek iki zincirli uzun DNA yapılır; DNA'nın bir bölümü bantla işaretlenerek belirli bir özelliği belirleyen gen gösterilir.",2,
  "DNA'yı doğru anlatıp geni DNA'nın bir bölümü olarak göstermeyen (ör. geni ayrı bir parça olarak yapan) cevap 1 puan."),
 ("Kromozomu göstermek için modelde ne yapılmalıdır? Bunun hücrede hangi zamana karşılık geldiğini yazınız.","DNA modeli makaralara sıkıca sarılarak kısa ve kalın bir yapı oluşturulur; bu, hücre bölünmesi sırasında DNA'nın proteinlerle paketlenerek kromozom oluşturmasına karşılık gelir.",3,
  "Sarma/paketleme fikrini doğru verip hücre bölünmesi zamanını yazmayan cevap 2 puan; kromozomu DNA'dan ayrı yeni bir parça olarak yapmayı öneren cevap 1 puan.")],"P52")
# O3 — veri toplama planı
CIZ["P53"]=tab(["Canlı","Vücut hücresindeki\nkromozom sayısı","Yetişkin bireyin\nyaklaşık kütlesi"],
 [["Sirke sineği","8","0,001 g"],["Kedi","38","4 kg"],["İnsan","46","70 kg"],["At","64","500 kg"],["Köpek","78","30 kg"],["Mısır","20","1 kg"]],gen=(5.0,2.7),sut=[.3,.36,.34])
o("hipotez_sinama","zor",
"Tolga, \"Kromozom sayısı arttıkça canlının vücut kütlesi de artar.\" hipotezini sınamak için bir kaynaktan altı canlıya ait verileri tabloya geçiriyor.",
[("Tablodaki verilerden hipotezi çürüten bir karşılaştırma yazınız.","Köpeğin 78 kromozomu atınkinden (64) fazladır ama köpeğin kütlesi (30 kg) atınkinden (500 kg) çok azdır. (İnsan-köpek karşılaştırması da kabul edilir: köpeğin kromozomu daha fazla, kütlesi daha azdır.)",2,
  "Çürüten bir çift seçip iki canlının hem kromozom sayısını hem kütlesini birlikte kullanmayan cevap 1 puan."),
 ("Tolga'nın hipotezini daha güvenilir sınaması için nasıl bir veri toplaması gerektiğini açıklayınız.","Çok sayıda ve farklı gruplardan (bitki, hayvan, böcek) canlının kromozom sayısını ve kütlesini güvenilir kaynaklardan toplamalı; verileri tabloda ya da grafikte karşılaştırıp kromozom sayısı arttıkça kütlenin düzenli artıp artmadığına bakmalıdır.",3,
  "Örnek sayısını artırmayı önerip farklı canlı gruplarına ya da karşılaştırma yöntemine değinmeyen cevap 2 puan; yalnız \"daha çok araştırma yapmalı\" diyen cevap 1 puan."),
 ("Bir canlının özelliklerini kromozom sayısının değil neyin belirlediğini yazınız.","Kromozomlardaki DNA'nın taşıdığı genler, yani genlerdeki nükleotidlerin diziliş sırası belirler.",2,
  "\"Genler\" deyip nükleotid dizilişine değinmeyen ya da yalnız \"DNA\" diyen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=harita({"h":(.9,3.2,"Hücre\nçekirdeği","#ede7f6"),"k":(4.3,3.2,"K","#fff9c4"),"d":(7.7,3.2,"DNA","#e3f2fd"),"g":(7.7,1.2,"L","#fff9c4"),"n":(4.3,1.2,"M","#fff9c4"),"b":(.7,1.2,"Organik\nbaz","#e8f5e9")},
 [("h","k","içinde\nbulundurur"),("k","d","paketlenmiş\nhâlidir"),("d","g","belirli\nbölümü"),("g","n","yapı birimi"),("n","b","yapısında\nbulundurur")],gen=(6,2.9),xl=(-.3,8.8),yl=(.5,3.9))
o("kavram_iliskisi","kolay",
"Deren, kalıtsal yapılarla ilgili bir kavram haritası hazırlamış ve üç kutuyu K, L ve M harfleriyle bırakmış.",
[("K, L ve M yerine gelmesi gereken kavramları yazınız.","K: Kromozom, L: Gen, M: Nükleotid",3,
  "Üç kavramdan ikisini doğru yazan cevap 2 puan, birini doğru yazan cevap 1 puan."),
 ("M ile gösterilen yapının organik baz dışındaki iki bileşenini yazınız.","Fosfat ve şeker",2,
  "Bileşenlerden yalnız birini yazan cevap 1 puan."),
 ("Haritaya göre bir hücrede L'nin sayısının K'nin sayısından fazla olmasının nedenini açıklayınız.","Her kromozom bir DNA molekülü içerir ve her DNA'da çok sayıda gen bulunur; bu yüzden bir hücredeki gen sayısı kromozom sayısından çok fazladır.",2,
  "\"Bir kromozomda çok gen vardır\" deyip DNA ile ilişkisini kurmayan cevap 1 puan.")],"P54")
# O5
GEM["P55"]=("""Three identical transparent glass test tubes standing side by side in a rack, clean textbook illustration, straight front view. Each tube contains the same amount of pale yellow banana liquid in the lower half and the same amount of clear alcohol on top. Next to each tube stands a small glass bottle of alcohol: next to tube 1 the bottle sits in a bowl full of ice cubes; next to tube 2 the bottle stands alone on the table (room temperature); next to tube 3 the bottle sits in a bowl of warm water with gentle steam. Result: tube 1 shows a large, thick white cloudy clump of threads at the border of the two layers; tube 2 shows a smaller, thinner white clump; tube 3 shows only a few faint white wisps. No text, no labels, no numbers.""",["1. tüp","2. tüp","3. tüp"])
o("deney_yorumlama","orta",
"Lale, eşit miktarda ezilmiş muz ve deterjanlı tuzlu su karışımı bulunan üç tüpe, farklı sıcaklıklarda bekletilmiş eşit miktarda alkol ekliyor ve sonuçları gözlüyor.",
[("Lale'nin deneyindeki bağımsız ve bağımlı değişkenleri yazınız.","Bağımsız değişken: eklenen alkolün sıcaklığı. Bağımlı değişken: iki katmanın sınırında toplanan beyaz ipliklerin (DNA'nın) miktarı.",2,
  "Değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Tüplerdeki sonuçlara göre DNA'yı en iyi görünür kılan koşulu ve gözlemini yazınız.","Buzlu (soğuk) alkol; buzlu alkolün eklendiği 1. tüpte en kalın beyaz iplik yığını oluşmuş, ılık alkolde yalnız birkaç ince iplik görülmüştür.",2,
  "Soğuk alkolü seçip tüplerdeki gözlemi (iplik miktarı farkını) gerekçe olarak kullanmayan cevap 1 puan."),
 ("Lale'nin vardığı sonuca daha çok güvenebilmesi için deneyini nasıl geliştirmesi gerektiğini yazınız.","Her sıcaklık için deneyi birkaç kez tekrarlamalı; toplanan ipliklerin miktarını gözle değil tartarak ya da ölçerek karşılaştırmalı, diğer koşulları (muz miktarı, bekleme süresi) aynı tutmalıdır.",2,
  "Tekrar ya da ölçüm önerilerinden yalnız birini yazan cevap 1 puan.")],"P55")
# O6
CIZ["P56"]=kartlar(["1. bitki · mor çiçek\nTACCGAGT","2. bitki · mor çiçek\nTACCGAGT","3. bitki · beyaz çiçek\nTACTGAGT"],fs=10.5,w=2.8,h=1.3,gen=(6,1.5))
o("karsilastirma","orta",
"Bir ziraat mühendisi, üç bezelye bitkisinde çiçek rengini belirleyen genin aynı bölümünü inceliyor ve her bitkinin bu bölümdeki bir zincirinin bazlarını kartlara yazıyor.",
[("Kartlara göre hangi bitkinin dizilişi diğerlerinden farklıdır? Farkın hangi konumda olduğunu yazınız.","3. bitkinin dizilişi farklıdır; dördüncü bazı T'dir, diğer iki bitkide bu konumda C bulunur.",2,
  "Farklı bitkiyi doğru bulup farkın yerini belirtmeyen cevap 1 puan."),
 ("Çiçek rengi farkını bu kartlardaki verilerle ilişkilendirerek açıklayınız.","Çiçek rengini belirleyen gendeki nükleotid dizilişi değiştiği için gen farklı bilgi taşır; bu yüzden 3. bitkinin çiçeği beyaz, aynı dizilişe sahip 1. ve 2. bitkilerin çiçekleri mordur.",3,
  "Diziliş farkını çiçek rengiyle ilişkilendirip 1. ve 2. bitkilerin aynı diziliş sayesinde aynı renkte olduğuna değinmeyen cevap 2 puan; yalnız \"genleri farklı\" diyen cevap 1 puan."),
 ("Üç bitkinin DNA'sında bulunan nükleotid çeşitlerini karşılaştırınız.","Üçünde de aynı dört çeşit nükleotid (adenin, timin, guanin, sitozin) bulunur; bitkileri ayıran çeşit değil diziliş sırasıdır.",2,
  "Çeşitlerin aynı olduğunu söyleyip farkın dizilişten geldiğini belirtmeyen cevap 1 puan.")],"P56")
# O7
def _iki_hucre(ax):
    L=[(1.0,"#7e57c2"),(.85,"#26a69a"),(.7,"#ef6c00"),(.55,"#c2185b"),(.4,"#1565c0")]
    for x0,et,cift in ((1.6,"1. hücre",True),(5.0,"2. hücre",False)):
        ax.add_patch(mp.Ellipse((x0,1.1),3.0,2.3,fc="#f1f8e9",ec="#2e7d32",lw=1.5))
        ax.add_patch(mp.Circle((x0,1.1),1.0,fc="#ede7f6",ec="#4527a0",lw=1.2))
        k=0
        for i,(h,c) in enumerate(L):
            for j in range(2 if cift else 1):
                xx=x0-.75+k*(.17 if cift else .33); _krom(ax,xx+(.0 if cift else .1),1.1,h=h,w=.07,fc=c,ec="#333",cift=False); k+=1
        ax.text(x0,-.3,et,ha="center",fontsize=10,weight="bold")
    ax.set_xlim(-.1,6.7); ax.set_ylim(-.55,2.35); ax.set_aspect("equal"); ax.axis("off")
CIZ["P57"]=(_iki_hucre,(5.2,2.3))
o("veri_yorumlama","orta",
"Bir araştırmacı, aynı bitkiden aldığı iki hücrenin çekirdeğindeki kromozomları sayıp boyutlarına göre çiziyor. Hücrelerden biri yapraktan alınmış bir vücut hücresi, diğeri bir üreme hücresidir.",
[("Hangi hücrenin üreme hücresi olduğunu çizimdeki kromozom sayılarını kullanarak yazınız.","2. hücre üreme hücresidir; 2. hücrede 5, 1. hücrede 10 kromozom vardır. Üreme hücresinde vücut hücresindekinin yarısı kadar kromozom bulunur.",2,
  "Doğru hücreyi seçip kromozom sayılarını gerekçe olarak vermeyen cevap 1 puan."),
 ("1. hücrede kromozomların nasıl bir düzende bulunduğunu açıklayınız.","1. hücrede her boyuttan ikişer kromozom vardır; kromozomlar beş çift oluşturur. 2. hücrede her çiftten yalnız bir kromozom bulunur.",2,
  "Çift düzeni fark edip 2. hücreyle karşılaştırmayan cevap 1 puan."),
 ("Bu bitkinin bir kök hücresinde kaç kromozom bulunacağını gerekçesiyle yazınız.","10 kromozom; kök hücresi de yaprak hücresi gibi bir vücut hücresidir ve aynı canlının vücut hücrelerinde kromozom sayısı aynıdır.",2,
  "Sayıyı doğru yazıp gerekçesini vermeyen cevap 1 puan.")],"P57")
# O8
CIZ["P58"]=kartlar(["1\nFosfat, şeker ve bir\norganik bazdan oluşur.","2\nBölünme sırasında\nmikroskopta görülür.","3\nBelirli bir özelliği\nbelirler.","4\nİki zincirli uzun\nbir moleküldür.","5\nDört çeşidi vardır.","6\nSayısı türe özgüdür."],fs=9,w=2.6,h=1.3,sut=3,gen=(6,2.7))
o("kavram_iliskisi","orta",
"Öğretmen, kalıtsal yapılarla ilgili altı bilgiyi numaralı kartlara yazmış. Öğrencilerden kartları nükleotid, gen, DNA ve kromozom başlıkları altında toplamalarını istiyor.",
[("Her kartın hangi kavrama ait olduğunu yazınız.","1: Nükleotid, 2: Kromozom, 3: Gen, 4: DNA, 5: Nükleotid, 6: Kromozom",3,
  "Altı karttan dört ya da beşini doğru eşleştiren cevap 2 puan, iki ya da üçünü doğru eşleştiren cevap 1 puan."),
 ("3 numaralı kartın ait olduğu kavramın 4 numaralı kartın ait olduğu kavramla ilişkisini açıklayınız.","Gen, DNA'nın belirli bir özelliği belirleyen bölümüdür; bir DNA molekülünde çok sayıda gen bulunur.",2,
  "Genin DNA'nın bir parçası olduğunu söyleyip bir DNA'da çok sayıda gen bulunduğuna değinmeyen cevap 1 puan."),
 ("6 numaralı karttaki bilgiyi bir örnekle açıklayınız.","Aynı türün bireylerinde kromozom sayısı aynıdır, türler arasında değişebilir; örneğin insanın vücut hücrelerinde 46, sirke sineğinde 8 kromozom bulunur.",2,
  "Doğru bir örnek verip türe özgülük açıklamasını yapmayan ya da örneksiz açıklama yapan cevap 1 puan.")],"P58")
# O9
GEM["P59"]=("""Four panels side by side, each a close-up of an item found at an investigation scene, placed on a grey evidence table next to a small plain evidence card without writing, clean illustration. Panel 1: a single human hair with the small whitish root bulb clearly visible at one end. Panel 2: a clear drinking glass with a faint lip mark on the rim. Panel 3: a small dried red drop of blood on a white cotton cloth. Panel 4: a few hair ends that were clearly cut with scissors (straight cut ends, no roots). No people, no text, no numbers, no letters.""",["1","2","3","4"])
o("neden_sonuc","zor",
"Bir adli bilimci, olay yerinde bulunan dört iz örneğinden DNA elde etmeye çalışacak. Bilimci, DNA'nın hücre çekirdeğinde bulunduğunu ve olgun alyuvarların çekirdeksiz olduğunu not ediyor.",
[("Saç kökü (1) ile bardak kenarındaki iz (2), farklı vücut bölgelerinden geldiği hâlde aynı kişiye ait olup olmadıkları DNA ile nasıl anlaşılabilir? Açıklayınız.","Bir kişinin bütün vücut hücreleri aynı zigottan geldiği için aynı DNA'yı taşır. Saç kökü hücrelerinden ve bardaktaki ağız içi hücrelerinden elde edilen DNA'ların nükleotid dizilişleri karşılaştırılır; aynıysa örnekler aynı kişiye aittir.",3,
  "Vücut hücrelerinin aynı DNA'yı taşıdığını söyleyip karşılaştırmanın nükleotid dizilişiyle yapıldığını belirtmeyen cevap 2 puan; yalnız \"DNA'ları karşılaştırılır\" diyen cevap 1 puan."),
 ("Kan lekesinden (3) DNA elde edilebilmesini, notta yazan bilgiyle birlikte açıklayınız.","Olgun alyuvarlar çekirdeksiz olduğu için DNA taşımaz; ancak kanda çekirdekli akyuvarlar da bulunur ve DNA bu hücrelerden elde edilir.",2,
  "Akyuvarlardan DNA elde edildiğini yazıp alyuvarların çekirdeksiz olduğunu kullanmayan cevap 1 puan."),
 ("Kökü olmayan kesilmiş saç uçlarının (4) bu inceleme için uygun olup olmadığını nedeniyle yazınız.","Kesilmiş saç ucu canlı, çekirdekli hücre içermez; DNA'nın bulunduğu çekirdekli hücreler saç kökündedir.",2,
  "\"Kök yok\" deyip çekirdekli hücre/DNA bağlantısını kurmayan cevap 1 puan.")],"P59")
# O10
GEM["P60"]=("""One panel: a student-made model on a classroom table, clean illustration. The model is a long flexible ladder made of two white pipe-cleaner side rails connected by many short coloured straw rungs (red, blue, green, yellow); along each rail there are alternating purple round beads and orange pentagon beads. The ladder is gently twisted like a spiral staircase for most of its length. At the right end, a long part of the same ladder is tightly coiled and wound into a short, thick X-shaped bundle. In the middle of the straight twisted part, a short section of about six rungs is wrapped with a band of red tape. No people, no text, no numbers.""",[])
o("model_degerlendirme","orta",
"Ekin, nükleotid, gen, DNA ve kromozom arasındaki ilişkiyi göstermek için tüylü tel, boncuk ve pipetlerle bir model yapmış ve sınıfa sunuyor.",
[("Ekin'in modelinde gen ve kromozom hangi bölümlerle temsil edilmiştir? Açıklayınız.","Kırmızı bantla sarılmış kısa bölüm gendir, çünkü DNA'nın belirli bir bölümüdür. Sağ uçta sıkıca sarılıp X biçimli kısa ve kalın yapı hâline getirilmiş bölüm kromozomdur, çünkü DNA'nın paketlenmiş hâlidir.",3,
  "İki yapıdan birini gerekçesiyle, diğerini gerekçesiz doğru gösteren cevap 2 puan; yalnız birini doğru gösteren cevap 1 puan."),
 ("Modelde bir nükleotidin hangi parçalardan oluştuğunu yazınız.","Bir mor boncuk (fosfat), bir turuncu beşgen boncuk (şeker) ve bu şekere bağlı bir renkli pipet parçası (organik baz).",2,
  "Üç parçadan ikisini doğru eşleştiren cevap 1 puan."),
 ("Modelin hücredeki gerçek durumu yansıtmayan bir yönünü belirtip nasıl düzeltilebileceğini yazınız.","Modelde DNA'nın bir kısmı açık, bir kısmı paketlenmiş gösterilmiştir; hücrede DNA bölünme sırasında bütünüyle paketlenerek kromozom olur. Ayrıca gerçek DNA'da çok sayıda gen vardır; modelde birden fazla bölüm farklı renkte bantla işaretlenebilir.",2,
  "Sınırlılığı doğru belirtip düzeltme önermeyen cevap 1 puan.")],"P60")
# O11
o("neden_sonuc","zor",
"Tek yumurta ikizi olan iki kardeş, ailelerinin geçmişini araştırmak için DNA testi yaptırıyor. Laboratuvar, iki kardeşin DNA sonuçlarının birbirinden ayırt edilemediğini bildiriyor.",
[("İkizlerin DNA'larının ayırt edilememesinin nedenini açıklayınız.","Tek yumurta ikizleri aynı zigotun ikiye ayrılmasıyla oluşur; bu yüzden DNA'larındaki nükleotid dizilişi aynıdır.",2,
  "\"Aynı zigottan gelirler\" ya da \"DNA'ları aynıdır\" ifadelerinden yalnız birini kullanan cevap 1 puan."),
 ("Yalnız kromozom sayılarına bakılarak bu ikizlerin, ikiz olmayan iki kardeşten ayırt edilip edilemeyeceğini nedeniyle yazınız.","Bütün insanların vücut hücrelerinde 46 kromozom vardır; kromozom sayısı aynı türdeki bireyleri ayırt etmez. Bireyleri ayıran nükleotid dizilişidir.",2,
  "Kromozom sayısının herkeste aynı olduğunu söyleyip ayırt edicinin diziliş olduğunu belirtmeyen cevap 1 puan."),
 ("DNA'ları aynı olan bu ikizlerden birinin kilo, ten rengi gibi özelliklerde zamanla diğerinden ayrılabilmesi için bir neden yazınız.","Beslenme, güneş ışığı, spor gibi çevre koşulları farklı olabilir; DNA aynı olsa da çevre etkisiyle bazı özellikler farklılaşabilir.",2,
  "Çevre etkisini söyleyip somut bir örnek vermeyen cevap 1 puan.")])
# O12
o("hata_bulma","orta",
"Yağız'ın sınav kâğıdındaki cevap şöyledir: \"Kromozomlar nükleotidlerden oluşur ve her kromozom tek bir gen taşır. Gen, DNA'nın tamamıdır. İnsanın vücut hücrelerindeki 46 kromozom, insanın en gelişmiş canlı olduğunu gösterir.\"",
[("Yağız'ın cevabındaki üç bilimsel hatayı belirleyiniz.","1) Bir kromozom tek bir gen değil, çok sayıda gen taşır. 2) Gen DNA'nın tamamı değil, belirli bir özelliği belirleyen bölümüdür. 3) Kromozom sayısı canlının gelişmişliğini göstermez.",3,
  "Üç hatadan ikisini belirleyen cevap 2 puan, birini belirleyen cevap 1 puan."),
 ("Kromozom ile nükleotid arasındaki ilişkiyi doğru biçimde ifade ediniz.","Nükleotidler art arda dizilerek DNA'yı oluşturur; DNA proteinlerle paketlenerek kromozomu oluşturur. Yani nükleotidler kromozomun içindeki DNA'nın yapı birimidir.",2,
  "Nükleotidlerin DNA'yı oluşturduğunu söyleyip DNA'nın paketlenerek kromozom olduğunu belirtmeyen cevap 1 puan."),
 ("Yağız'ın üçüncü cümlesini çürütmek için kullanılabilecek bir örnek veriniz.","Köpeğin vücut hücrelerinde 78, patatesin 48 kromozom bulunur; ikisinin de kromozom sayısı insanınkinden fazladır.",2,
  "Örnek verip kromozom sayısını yazmayan cevap 1 puan.")])
# O13
def _harita3(ax):
    G=[("1. kromozom",[(.8,"#e53935","Çiçek rengi"),(.35,"#1e88e5","Tohum şekli")]),("2. kromozom",[(.65,"#43a047","Gövde boyu")]),("3. kromozom",[(.75,"#fb8c00","Yaprak biçimi"),(.4,"#8e24aa","Tohum rengi"),(.15,"#6d4c41","Kök uzunluğu")])]
    for k,(et,bant) in enumerate(G):
        x=.6+k*2.2; h=2.4
        _krom(ax,x,1.2,h=h,w=.34,fc="#e0e0e0",ec="#424242",bant=[(b[0],b[1]) for b in bant],cift=False,sent=.5)
        for o_,c,t in bant: y=1.2-h*.5+o_*h; ax.plot([x+.2,x+.42],[y,y],c="#555",lw=.8); ax.text(x+.46,y,t,va="center",fontsize=8.6)
        ax.text(x,-.25,et,ha="center",fontsize=9.5,weight="bold")
    ax.set_xlim(0,7.0); ax.set_ylim(-.5,2.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P61"]=(_harita3,(5.6,2.3))
o("kavram_iliskisi","orta",
"Bir genetik bilimci, araştırdığı bir bitkinin üç kromozomunu ve bazı özellikleri belirleyen bölümlerin bu kromozomlardaki yerlerini bir haritada gösteriyor.",
[("Haritada kaç gen gösterilmiştir? Bu genlerin kaç farklı DNA molekülü üzerinde bulunduğunu gerekçesiyle yazınız.","6 gen gösterilmiştir; her kromozom bir DNA molekülünün paketlenmiş hâli olduğundan genler 3 farklı DNA molekülü üzerindedir.",3,
  "Gen sayısını doğru yazıp DNA sayısını gerekçesiz veren cevap 2 puan; yalnız gen sayısını ya da yalnız DNA sayısını doğru veren cevap 1 puan."),
 ("Haritaya göre \"Her kromozom yalnızca bir özelliği belirler.\" ifadesini değerlendiriniz.","İfade yanlıştır; örneğin 1. kromozom hem çiçek rengini hem tohum şeklini, 3. kromozom üç farklı özelliği belirleyen genleri taşır.",2,
  "İfadenin yanlış olduğunu söyleyip haritadan örnek vermeyen cevap 1 puan."),
 ("\"Çiçek rengi\" ile \"Tohum şekli\" genlerinin farklı özellikleri belirlemesinin nedenini nükleotidler açısından açıklayınız.","İki gen de aynı dört çeşit nükleotidden oluşur ama nükleotidlerin sayısı ve diziliş sırası farklıdır; bu yüzden farklı bilgiler taşırlar.",2,
  "Diziliş farkını söyleyip nükleotid çeşitlerinin aynı olduğuna değinmeyen cevap 1 puan.")],"P61")
# O14
o("varsayim","orta",
"Bir insan vücudu, tek bir zigotun art arda bölünmesiyle oluşan trilyonlarca hücreden meydana gelir. Bu hücrelerin hepsi aynı DNA'yı taşır.",
[("Vücut hücrelerinin her biri farklı bir DNA taşısaydı, adli tıpta kişi belirlemede nasıl bir sorun ortaya çıkardı? Açıklayınız.","Farklı hücrelerden (örneğin saç ve kan) alınan DNA'lar aynı kişiye ait olsa bile eşleşmezdi; bu yüzden olay yerindeki örnekle kişiden alınan örnek karşılaştırılamaz, kişi belirlenemezdi.",3,
  "Karşılaştırmanın yapılamayacağını söyleyip nedenini farklı hücrelerin farklı DNA taşımasına bağlamayan cevap 2 puan; yalnız \"sorun olur\" diyen cevap 1 puan."),
 ("Aynı DNA'yı taşıyan sinir ve kas hücrelerinin farklı görevler yapabilmesini açıklayınız.","Hücreler aynı genleri taşır ama her hücre bu genlerin farklı olanlarını kullanır; sinir hücresinde iletimle, kas hücresinde kasılmayla ilgili genler çalışır.",2,
  "Farklı genlerin kullanıldığını söyleyip örnek vermeyen cevap 1 puan.")])
# O15 — çözüm tasarlatan
CIZ["P62"]=tab(["Örnek","Hücrelerin bölünme durumu","Hazırlama kolaylığı"],
 [["Soğan kök ucu","Çok sayıda bölünen hücre","Kolay"],["Olgun soğan yaprağı","Bölünen hücre çok az","Kolay"],["Kuru soğan kabuğu","Hücreler canlı değil","Çok kolay"],["Elodea yaprağı","Bölünen hücre çok az","Kolay"]],gen=(5.8,2.3),sut=[.28,.44,.28])
o("karar_tasarim","zor",
"Biyoloji öğretmeni, sınıfta öğrencilere kromozomları mikroskopta göstermek istiyor ve elindeki örneklerle ilgili bilgileri bir tabloya yazıyor.",
[("Öğretmenin hangi örneği seçmesi gerektiğini gerekçesiyle yazınız.","Soğan kök ucu seçilmelidir; kromozomlar yalnız bölünen hücrelerde belirgin görülür ve kök ucunda çok sayıda bölünen hücre vardır.",2,
  "Doğru örneği seçip gerekçede bölünme ile kromozomların belirginleşmesi arasındaki ilişkiyi kurmayan cevap 1 puan."),
 ("En kolay hazırlanan örnek olan kuru soğan kabuğunun bu iş için uygun olup olmadığını nedeniyle açıklayınız.","Kuru kabuktaki hücreler canlı değildir ve bölünmez; DNA paketlenip kromozom oluşturmadığı için kromozomlar görülemez.",2,
  "Hücrelerin bölünmediğini söyleyip kromozom oluşumuyla ilişkilendirmeyen cevap 1 puan."),
 ("Preparatta kromozomları daha belirgin görmek için öğretmenin uygulayabileceği iki önlemi yazınız.","Örneği uygun bir boyayla boyamak; kök ucunun yalnızca en uçtaki birkaç milimetresini kullanıp ince ve tek katlı preparat hazırlamak; büyük büyütmeli objektifle incelemek.",3,
  "Yalnız bir uygun önlem yazan cevap 2 puan; önlem yerine yalnız \"dikkatli bakılmalı\" gibi genel bir ifade yazan cevap 1 puan.")],"P62")
