KOD="FB.6.2.3"; AD="Sürat ve hız kavramlarını karşılaştırabilme"
from ciz import *
import textwrap, re as _re
import matplotlib.patches as mp

# ---------------- soru kurucu kısaltmalar: s=[doğru,(çeldirici,gerekçe)x3]
_ON=["Yalnız I","Yalnız II","Yalnız III","I ve II","I ve III","II ve III","I, II ve III"]
def q(tip,kurgu,kalip,z,k,s,coz,g=None,islev=None,sira=False,baglam=True):
    ss=[s[0]]+[a for a,_ in s[1:]]; cc=[None]+[b for _,b in s[1:]]
    x=dict(tip=tip,kurgu=kurgu,kalip=kalip,z=z,k=k,coz=coz,baglam=baglam)
    if sira:
        an=(lambda t:_ON.index(t)) if ss[0] in _ON else (lambda t:float(_re.search(r"[\d,]+",t).group().replace(",",".")))
        i=sorted(range(4),key=lambda j:an(ss[j])); x["dogru"]=ss[0]; x["sira"]=True; ss=[ss[j] for j in i]; cc=[cc[j] for j in i]
    x["s"]=ss; x["cel"]=cc
    if g: x["g"]=g; x["islev"]=islev
    return x
def oy(tip,z,k,p,g=None): 
    x=dict(tip=tip,z=z,k=k,p=p)
    if g: x["g"]=g
    return x

# ---------------- yardımcı çizimler
RK=["#1565c0","#c62828","#2e7d32","#6a1b9a","#ef6c00"]
def _okk(ax,a,b,c="#1565c0",lw=3,ms=18,ls="-"): ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=ms,color=c,lw=lw,shrinkA=0,shrinkB=0,ls=ls,zorder=4))
def tab(bas,sat,w=None,fs=10,sar=None,h=.42,baslik=None,renk="#dbe8f5"):
    """Veri tablosu: w sütun genişlikleri (inç), sar: hücre sarma (karakter)."""
    n=len(bas); hep=[bas]+sat
    if sar: hep=[[textwrap.fill(str(t),sar[j]) for j,t in enumerate(r)] for r in hep]
    if not w: w=[max(max(len(p) for p in str(r[j]).split("\n")) for r in hep)*.088*fs/10+.3 for j in range(n)]
    hs=[h+(max(str(t).count("\n") for t in r))*.19 for r in hep]; W=sum(w); H=sum(hs)+(.35 if baslik else 0)
    def f(ax):
        ax.set_xlim(-.05,W+.05); ax.set_ylim(-H-.05,.05); ax.axis("off"); y=0
        if baslik: ax.text(W/2,-.15,baslik,ha="center",va="center",fontsize=fs,weight="bold"); y=-.35
        for i,(r,hh) in enumerate(zip(hep,hs)):
            x=0
            for j,t in enumerate(r):
                ax.add_patch(Rectangle((x,y-hh),w[j],hh,fc=renk if i==0 else ("#fff" if i%2 else "#f6f9fc"),ec="#607d8b",lw=1))
                ax.text(x+w[j]/2,y-hh/2,t,ha="center",va="center",fontsize=fs,weight="bold" if i==0 else "normal",linespacing=1.15); x+=w[j]
            y-=hh
    return (f,(min(6,W+.35),H+.35))
def _cisim(ax,x,y,t,w=1.5,h=1.0,fc="#e0c097"):
    ax.add_patch(mp.FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0,rounding_size=.08",fc=fc,ec="#5d4037",lw=1.4,zorder=3)); ax.text(x,y,t,ha="center",va="center",fontsize=10.5,weight="bold",zorder=5)
def dizi(items,sc,ncol=2,gen=(5.8,3),hw=4.2,vh=2.4,fc="#e0c097"):
    """items: [(ad, [sağa kuvvetler (etiket,uzunluk)], [sola ...], yukarı?, aşağı?)]"""
    def f(ax):
        nr=(len(items)+ncol-1)//ncol; ax.set_xlim(-hw,hw*(2*ncol-1)); ax.set_ylim(-vh*(nr-1)-vh/2,vh/2); ax.axis("off")
        for i,it in enumerate(items):
            cx=(i%ncol)*2*hw; cy=-(i//ncol)*vh; ad,R,L=it[:3]; _cisim(ax,cx,cy,ad,fc=fc)
            for lst,s in ((R,1),(L,-1)):
                for j,(et,u) in enumerate(lst):
                    yy=cy+(j-(len(lst)-1)/2)*.62*-1; _okk(ax,(cx+s*.75,yy),(cx+s*(.75+u*sc),yy),RK[0] if s>0 else RK[1])
                    ax.text(cx+s*(.85+u*sc),yy,et,ha="left" if s>0 else "right",va="center",fontsize=10)
    return (f,gen)
def kareli(rows,nx,ny,gen=(5.6,3),olcek=None,ozel=None):
    """rows: [(x0,y,uzunluk işaretli,renk,etiket)] kareli kâğıtta oklar"""
    def f(ax):
        ax.set_xlim(-.2,nx+.2); ax.set_ylim(-1.0 if olcek else -.2,ny+.2); ax.set_aspect("equal"); ax.axis("off")
        for i in range(nx+1): ax.plot([i,i],[0,ny],c="#b0bec5",lw=.8)
        for i in range(ny+1): ax.plot([0,nx],[i,i],c="#b0bec5",lw=.8)
        for x0,y,u,c,e in rows:
            _okk(ax,(x0,y),(x0+u,y),c,3.2)
            ax.text(x0+u/2,y+.42,e,ha="center",va="center",fontsize=10,weight="bold",color=c,bbox=dict(fc="white",ec="none",pad=.8),zorder=6)
        if ozel: ozel(ax)
        if olcek: ax.text(nx/2,-.6,olcek,ha="center",va="center",fontsize=10)
    return (f,gen)
def defter(baslik,sat,gen=(5.4,2.6),fs=10.5):
    def f(ax):
        n=len(sat); ax.set_xlim(0,10); ax.set_ylim(-n-.4,1.1); ax.axis("off")
        ax.add_patch(Rectangle((0,-n-.4),10,n+1.5,fc="#fffdf0",ec="#8d6e63",lw=1.4)); ax.plot([.7,.7],[-n-.4,1.1],c="#e57373",lw=1)
        ax.text(1,.45,baslik,va="center",fontsize=fs,weight="bold")
        for i,t in enumerate(sat):
            ax.plot([0,10],[-i-.02,-i-.02],c="#bbdefb",lw=.8); ax.text(1,-i-.5,t,va="center",fontsize=fs)
    return (f,gen)
def kartlar(K,ncol=2,sar=24,gen=(5.6,2.6),renk=("#e3f2fd","#fff3e0","#e8f5e9","#fce4ec","#ede7f6")):
    def f(ax):
        nr=(len(K)+ncol-1)//ncol; ax.set_xlim(0,ncol); ax.set_ylim(-nr,0); ax.axis("off")
        for i,(b,t) in enumerate(K):
            x=i%ncol; y=-(i//ncol); ax.add_patch(mp.FancyBboxPatch((x+.05,y-.93),.9,.86,boxstyle="round,pad=0,rounding_size=.04",fc=renk[i%5],ec="#546e7a",lw=1.3))
            ax.text(x+.5,y-.24,b,ha="center",va="center",fontsize=10.5,weight="bold"); ax.text(x+.5,y-.62,textwrap.fill(t,sar),ha="center",va="center",fontsize=10)
    return (f,gen)
def grup(ad,seri,et,yl,gen=(5.4,3),renk=("#1e88e5","#fb8c00"),ust=1.25):
    def f(ax):
        n=len(seri); w=.76/n; x=np.arange(len(ad)); m=max(max(s) for s in seri)
        for i,(s,e) in enumerate(zip(seri,et)):
            b=ax.bar(x+(i-(n-1)/2)*w,s,w*.94,label=e,color=renk[i],ec="#333",hatch="" if i==0 else "//")
            for xx,v in zip(x+(i-(n-1)/2)*w,s): ax.text(xx,v+m*.02,f"{v:g}".replace(".",","),ha="center",fontsize=10)
        ax.set_xticks(x); ax.set_xticklabels(ad,fontsize=10.5); ax.set_ylabel(yl,fontsize=10); ax.set_ylim(0,m*ust); ax.tick_params(axis="y",labelsize=9.5)
        if n>1: ax.legend(fontsize=9.5,ncol=n,loc="upper center",frameon=False)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
def yonlu(ad,v,yl="Bileşke kuvvet (N)",gen=(5.2,3)):
    def f(ax):
        m=max(abs(a) for a in v); ax.barh(range(len(v)),v,height=.55,color="#90a4ae",ec="#333"); ax.axvline(0,c="k",lw=1.4)
        for i,a in enumerate(v): ax.text(a+(m*.05 if a>0 else -m*.05 if a<0 else m*.05),i,f"{abs(a)}",va="center",ha="left" if a>=0 else "right",fontsize=10.5)
        ax.set_yticks(range(len(v))); ax.set_yticklabels(ad,fontsize=10.5); ax.invert_yaxis(); ax.set_xlim(-m*1.3,m*1.3); ax.set_xticks([])
        ax.set_xlabel("◄ sola          "+yl+"          sağa ►",fontsize=10); ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(length=0)
    return (f,gen)
def _dinamo(ax,x,y,oku,yon=1,mx=10,gizli=False,ad=None):
    """x: halka kancası; yon=1 sağa çeken dinamometre. gövde 4 birim; ölçek halkadan uzağa doğru artar"""
    L=4.2; a=x+yon*.7; ax.plot([x,a],[y,y],c="#444",lw=2)
    x0=min(a,a+yon*L); ax.add_patch(Rectangle((x0,y-.42),L,.84,fc="#fff8e1" if not gizli else "#cfd8dc",ec="#333",lw=1.4))
    if gizli: ax.text(x0+L/2,y,"ölçek kapalı",ha="center",va="center",fontsize=9.5)
    else:
        for i in range(mx+1):
            xx=a+yon*(.35+i*(L-.7)/mx); b=i%2==0; ax.plot([xx,xx],[y+.42,y+(.17 if b else .27)],c="#333",lw=1)
            if b: ax.text(xx,y+.62,str(i),ha="center",va="center",fontsize=9)
        xx=a+yon*(.35+oku*(L-.7)/mx); ax.plot([a,xx],[y-.1,y-.1],c="#c62828",lw=3.4); ax.plot([xx,xx],[y-.36,y+.2],c="#c62828",lw=2.4)
    e=a+yon*L; ax.add_patch(Circle((e+yon*.2,y),.2,fc="none",ec="#333",lw=1.6))
    if ad: ax.text(x0+L/2,y-.72,ad,ha="center",va="center",fontsize=10,weight="bold")
def yollar(R,nx,ny,gen=(5,3.4),nok=(),olcek=None,yon=True,yazi=(),dolu=()):
    """Kareli planda yollar. R:[(noktalar,renk,etiket,(ex,ey))]; nok:[(x,y,ad,dx,dy)]"""
    def f(ax):
        ax.set_xlim(-.6,nx+(1.6 if yon else .6)); ax.set_ylim(-1.0 if olcek else -.6,ny+.6); ax.set_aspect("equal"); ax.axis("off")
        for i in range(nx+1): ax.plot([i,i],[0,ny],c="#cfd8dc",lw=.8,zorder=0)
        for i in range(ny+1): ax.plot([0,nx],[i,i],c="#cfd8dc",lw=.8,zorder=0)
        for (x,y,w,h,c,t) in dolu:
            ax.add_patch(Rectangle((x,y),w,h,fc=c,ec="#90a4ae",zorder=1)); ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=9)
        for P,c,e,pe in R:
            for a,b in zip(P,P[1:]): _okk(ax,a,b,c,2.6,14)
            if e: ax.text(*pe,e,ha="center",va="center",fontsize=10.5,weight="bold",color=c,bbox=dict(fc="white",ec="none",pad=.6),zorder=6)
        for x,y,t,dx,dy in nok:
            ax.plot(x,y,"o",c="#212121",ms=7,zorder=7); ax.text(x+dx,y+dy,t,ha="center",va="center",fontsize=10,weight="bold",zorder=8,bbox=dict(fc="white",ec="none",pad=.4))
        if yon:
            cx,cy=nx+1.0,ny-.9
            for t,(a,b) in {"K":(0,1),"G":(0,-1),"D":(1,0),"B":(-1,0)}.items():
                ax.plot([cx,cx+.32*a],[cy,cy+.32*b],c="#333",lw=1.4); ax.text(cx+.55*a,cy+.6*b,t,ha="center",va="center",fontsize=9)
        for x,y,t in yazi: ax.text(x,y,t,ha="center",va="center",fontsize=9.5)
        if olcek: ax.text(nx/2,-.65,olcek,ha="center",va="center",fontsize=9.5)
    return (f,gen)
def agac(k,d,y,gen=(5.8,3.1)):
    """Üç ifadeli dallanmış ağaç; k kök, d doğru dalı, y yanlış dalı; 4 çıkış"""
    def f(ax):
        ax.set_xlim(0,12); ax.set_ylim(0,6); ax.axis("off")
        def ku(x,yy,t,fc): ax.text(x,yy,textwrap.fill(t,19),ha="center",va="center",fontsize=9.2,bbox=dict(boxstyle="round,pad=.35",fc=fc,ec="#455a64"),zorder=3)
        ku(2,3,k,"#e3f2fd"); ku(7.1,4.6,d,"#fff8e1"); ku(7.1,1.4,y,"#fff8e1")
        def bg(a,b,t): ax.plot([a[0],b[0]],[a[1],b[1]],c="#555",lw=1.3,zorder=1); ax.text((a[0]+b[0])/2,(a[1]+b[1])/2,t,ha="center",va="center",fontsize=10,weight="bold",bbox=dict(fc="white",ec="none",pad=.8))
        bg((3.4,3),(6,4.6),"D"); bg((3.4,3),(6,1.4),"Y")
        for i,(a,yy,t) in enumerate(((4.6,5.4,"D"),(4.6,3.8,"Y"),(1.4,2.2,"D"),(1.4,.6,"Y"))):
            bg((8.5,a),(10.5,yy),t); ax.text(11.2,yy,f"{i+1}. çıkış",ha="center",va="center",fontsize=9.5,weight="bold",bbox=dict(boxstyle="round,pad=.25",fc="#e8f5e9",ec="#2e7d32"))
    return (f,gen)

# ---------------- görseller
def _venn(ax):
    ax.set_xlim(-4.6,4.6); ax.set_ylim(-2.4,2.9); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(mp.Circle((-1.35,0),2.3,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5)); ax.add_patch(mp.Circle((1.35,0),2.3,fc="#ffe0b2",ec="#e65100",alpha=.55,lw=1.5))
    ax.text(-2.2,2.6,"SÜRAT",ha="center",fontsize=10.5,weight="bold"); ax.text(2.2,2.6,"HIZ",ha="center",fontsize=10.5,weight="bold")
    for x,y,t in ((-2.45,.2,"1. Alınan yol\nile ilgilidir."),(0,.75,"2. Zamanla\nilgilidir."),(0,-.75,"3. Yön\nbildirir."),(2.5,.2,"4. Yer değiştirme\nile ilgilidir.")): ax.text(x,y,t,ha="center",va="center",fontsize=9.3)
def _ruzgar(ax):
    ax.set_xlim(0,12); ax.set_ylim(0,6.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(mp.FancyBboxPatch((.3,.3),11.4,5.8,boxstyle="round,pad=0,rounding_size=.5",fc="#e8f5e9",ec="#66bb6a",lw=1.4))
    for x,y,ad,v,(a,b) in ((2.7,4.5,"P","20 km/h",(1,0)),(8.2,4.5,"R","35 km/h",(0,1)),(2.7,1.7,"S","20 km/h",(-1,0)),(8.2,1.7,"T","15 km/h",(-1,0))):
        ax.plot(x,y,"o",c="#333",ms=7); ax.text(x,y+.5 if b==0 else y-.45,ad,ha="center",va="center",fontsize=11,weight="bold"); _okk(ax,(x+.35*a,y+.25*b),(x+1.75*a,y+1.4*b),RK[0])
        ax.text(x,y-.6 if b==0 else y-1.0,v,ha="center",va="center",fontsize=10)
    ax.text(11.1,5.4,"K",ha="center",va="center",fontsize=9.5,weight="bold"); _okk(ax,(11.1,4.3),(11.1,5.15),"#333",1.6,10)
def _harita(ax):
    ax.set_xlim(0,12); ax.set_ylim(0,6.2); ax.axis("off")
    def ku(x,y,t,fc): ax.text(x,y,t,ha="center",va="center",fontsize=10.5,weight="bold",bbox=dict(boxstyle="round,pad=.45",fc=fc,ec="#455a64"),zorder=5)
    P={"SÜRAT":(1.6,4.6),"HIZ":(1.6,1.5),"yer değiştirme":(9.8,5.4),"alınan yol":(9.8,3.5),"yön bilgisi":(9.8,1.7),"m/s, km/h":(5.7,.5)}
    for a,b,n,t in (("SÜRAT","yer değiştirme",1,"birim zamandaki"),("HIZ","alınan yol",2,"birim zamandaki"),("HIZ","yön bilgisi",3,"içerir")):
        (x,y),(u,v)=P[a],P[b]; ax.plot([x,u],[y,v],c="#607d8b",lw=1.5,zorder=1); ax.text(x+(u-x)*.5,y+(v-y)*.5,f"{n}: {t}",ha="center",va="center",fontsize=9.5,bbox=dict(fc="white",ec="none",pad=1),zorder=4)
    ax.plot([1.6,5.7],[1.5,.5],c="#607d8b",lw=1.5,zorder=1); ax.text(3.6,1.0,"4: birimi",ha="center",va="center",fontsize=9.5,bbox=dict(fc="white",ec="none",pad=1),zorder=4)
    for k,(x,y) in P.items(): ku(x,y,k,"#bbdefb" if k in ("SÜRAT","HIZ") else "#fff8e1")
def _hat(ax):
    ax.set_xlim(-1.2,13.2); ax.set_ylim(-2.4,2.6); ax.axis("off")
    for y,c,ad,sa,sb in ((1.1,RK[0],"Mavi tren","08.00","08.12"),(-1.1,RK[1],"Kırmızı tren","08.12","08.00")):
        ax.plot([0,12],[y,y],c=c,lw=4); _okk(ax,(5,y),(7.2,y),c,3,20) if y>0 else _okk(ax,(7.2,y),(5,y),c,3,20)
        for i,t in enumerate(("Liman","Çarşı","Müze","Stadyum")): ax.plot(i*4,y,"o",ms=11,c="white",mec="#222",mew=2,zorder=5); ax.text(i*4,y+.55,t,ha="center",va="center",fontsize=9.5)
        ax.text(0,y-.6,sa,ha="center",va="center",fontsize=9.5); ax.text(12,y-.6,sb,ha="center",va="center",fontsize=9.5); ax.text(6,y-.6,ad,ha="center",va="center",fontsize=10,weight="bold",color=c)
def _ekran(ax):
    ax.set_xlim(0,8.4); ax.set_ylim(0,6); ax.axis("off"); ax.add_patch(mp.FancyBboxPatch((.2,.2),8,5.6,boxstyle="round,pad=0,rounding_size=.5",fc="#263238",ec="#111",lw=2))
    for i,(b,t) in enumerate((("1. GÖSTERGE","Tekerleğin aldığı\ntoplam yol: 6 km"),("2. GÖSTERGE","Başlangıca düz\nuzaklık: 4 km"),("3. GÖSTERGE","18 km/h"),("4. GÖSTERGE","Süre: 20 dakika"))):
        x=.55+(i%2)*3.75; y=3.15-(i//2)*2.6; ax.add_patch(mp.FancyBboxPatch((x,y),3.5,2.3,boxstyle="round,pad=0,rounding_size=.2",fc="#eceff1",ec="#90a4ae")); ax.text(x+1.75,y+1.85,b,ha="center",va="center",fontsize=9.5,weight="bold"); ax.text(x+1.75,y+.85,t,ha="center",va="center",fontsize=10)
def _saat(ax):
    bos(ax,(-1.7,1.7),(-1.45,1.45)); ax.add_patch(Circle((0,0),1.15,fc="#fffde7",ec="#333",lw=2.4))
    for h in range(1,13):
        t=np.radians(90-30*h); ax.text(.95*np.cos(t),.95*np.sin(t),str(h),ha="center",va="center",fontsize=10,weight="bold")
    ax.plot([0,0],[0,.78],c="#c62828",lw=3); ax.plot([0,-.3],[0,.42],c="#333",lw=4.5); ax.plot(0,0,"o",c="#333",ms=7); ax.plot(0,.78,"*",c="#ef6c00",ms=13,mec="#333")
def _seritler(ax):
    ax.set_xlim(-2,21); ax.set_ylim(-3.9,1.3); ax.axis("off")
    for i,(ad,a,b,c) in enumerate((("K",10,14,RK[0]),("L",1,13,RK[2]),("M",19,11,RK[1]))):
        y=-1.6*i; ax.add_patch(Rectangle((-.4,y-.55),21,1.1,fc="#eceff1",ec="#90a4ae")); ax.text(-1.2,y,ad,ha="center",va="center",fontsize=11,weight="bold")
        for k in range(0,21): ax.plot([k,k],[y-.55,y-.38],c="#546e7a",lw=.9)
        ax.add_patch(Rectangle((a-.45,y-.25),.9,.5,fc="white",ec=c,lw=1.8,ls="--",zorder=5)); ax.add_patch(Rectangle((b-.45,y-.25),.9,.5,fc=c,ec="#222",zorder=5)); _okk(ax,(a+(.55 if b>a else -.55),y),(b-(.55 if b>a else -.55),y),c,2,13)
    ax.text(10,1.0,"Kesikli kutu: ilk yer      Dolu kutu: 10 saniye sonraki yer",ha="center",va="center",fontsize=9.5)
def _cizgi(ax):
    ax.set_xlim(-.6,12.6); ax.set_ylim(-1.3,3.6); ax.axis("off"); ax.plot([0,12],[0,0],c="#333",lw=2)
    for x,t in ((0,"Kapı"),(4,"Çeşme"),(8,"Bank"),(12,"Salıncak")): ax.plot(x,0,"o",c="#333",ms=8); ax.text(x,-.75,t,ha="center",va="center",fontsize=10,weight="bold")
    for y,ad,P,c in ((3,"Naz",(0,8,4),RK[0]),(2,"Eren",(0,4),RK[2]),(1,"Işık",(0,12),RK[1])):
        for j,(a,b) in enumerate(zip(P,P[1:])): _okk(ax,(a,y-.3*j),(b,y-.3*j),c,2.4,14)
        ax.text(P[1]+.35,y,ad,ha="left",va="center",fontsize=10,weight="bold",color=c)
_G,_K,_Y=RK[0],RK[1],RK[2]
CIZ={
 "P01":yollar([([(1,1),(1,4),(6,4)],_G,"",(0,0))],8,5,gen=(5,3.1),nok=[(1,1,"A (fırın)",0,-.5),(1,4,"B (köprü)",0,.5),(6,4,"C (okul)",.3,.5)],dolu=[(2.2,1.2,3.4,1.8,"#bbdefb","göl")]),
 "P03":tab(["Drone","Göstergesi","Uçuş yönü","Uçuş süresi"],[["K","12 m/s","doğu","5 dakika"],["L","12 m/s","batı","5 dakika"],["M","15 m/s","doğu","5 dakika"],["N","12 m/s","doğu","8 dakika"]]),
 "P05":tab(["Öğrenci","İzlediği yol","Alınan yol","Yer değiştirme"],[["Rüya","Sınıftan kantine, dolambaçlı","60 m","45 m"],["Kerem","Kapıdan ağaca, düz","30 m","30 m"],["Mina","Sahada bir tur, başa dönüş","120 m","0 m"],["Bilge","Kütüphaneden bahçeye, dolambaçlı","40 m","55 m"]],sar=[9,19,12,14],w=[1.0,1.95,1.25,1.5]),
 "P07":yollar([([(1,1),(1,5),(7,5),(7,4)],_G,"1",(4,5.4)),([(1,1),(7,4)],_K,"2",(3.6,2.75)),([(1,1),(8,1),(8,4),(7,4)],_Y,"3",(4.6,.6))],9,6,gen=(5,3.3),nok=[(1,1,"Kamp",-.2,-.5),(7,4,"Göl",.1,-.55)],yon=False),
 "P09":(_venn,(5.4,3.1)),
 "P11":yollar([([(1,1),(5,1),(5,3)],_G,"Mavi robot",(3,1.45)),([(8,1),(8,3),(9,3),(9,1),(10,1)],_K,"Kırmızı robot",(8.8,3.5))],12,5,gen=(5.8,2.7),nok=[(1,1,"başlangıç",0,-.5),(5,3,"bitiş",0,.5),(8,1,"başlangıç",-.5,-.5),(10,1,"bitiş",.4,-.5)],yon=False),
 "P13":kartlar([("1. kart","m"),("2. kart","km/h"),("3. kart","s"),("4. kart","m/s"),("5. kart","N"),("6. kart","kg")],ncol=3,gen=(5,2.1)),
 "P15":(_hat,(5.9,2.9)),
 "P17":(_ruzgar,(5.6,3.1)),
 "P20":(_harita,(5.9,3.2)),
 "P22":yollar([([(1,3),(1,5),(4,5),(4,3)],_G,"1",(2.5,4.5)),([(7,3),(10,3),(10,5)],_K,"2",(8.5,3.5)),([(4,1),(7,1)],_Y,"3",(5.5,1.5)),([(15,2),(15,4),(12,4),(12,2)],"#6a1b9a","4",(13.5,3.5))],16,6,gen=(6,2.8),nok=[(1,3,"",0,0),(7,3,"",0,0),(4,1,"",0,0),(15,2,"",0,0)],yazi=[(8,-.45,"Siyah nokta: başlangıç     Son okun ucu: bitiş")]),
 "P25":(_ekran,(5,3.4)),
 "P26":tab(["Gün","İzlenen yol","Alınan yol","Süre"],[["Pazartesi","park yolu","900 m","15 dakika"],["Salı","park yolu","900 m","10 dakika"],["Çarşamba","çarşı yolu","1200 m","15 dakika"]]),
 "P28":(_saat,(3.4,3)),
 "P29":(_seritler,(5.8,2.4)),
 "P32":kartlar([("1. mesaj","Araç 80 km/h ile gidiyor."),("2. mesaj","Araç kuzeye doğru gidiyor."),("3. mesaj","Araç kuzeye doğru 80 km/h ile gidiyor."),("4. mesaj","Araç 2 saattir yolda, 150 km yol aldı.")]),
 "P35":tab(["Dakika","Süratgöstergesi","Pusula"],[["1. dakika","20 km/h","kuzey"],["2. dakika","20 km/h","doğu"],["3. dakika","35 km/h","doğu"],["4. dakika","35 km/h","doğu"]]),
 "P38":tab(["Sporcu","Alınan yol","Yer değiştirme","Süre"],[["K","200 m","kaydedilmedi","100 s"],["L","150 m","90 m, doğu","kaydedilmedi"],["M","300 m","120 m, kuzey","150 s"],["N","kaydedilmedi","80 m, batı","40 s"]]),
 "P41":yollar([([(1,1),(6,1),(6,3),(1,3)],_G,"",(0,0))],8,4,gen=(5,2.7),nok=[(1,1,"depo",0,-.5),(1,3,"iskele",0,.5)],olcek="1 kare = 10 m"),
 "P42":yollar([([(1,1),(4,1),(4,2),(3,2)],_G,"K robotu",(2.3,1.5)),([(7,1),(7,4)],_K,"",(0,0)),([(7,4),(8,4),(8,3)],_K,"L robotu",(7.6,4.5))],10,5,gen=(5.4,2.9),nok=[(1,1,"",0,0),(7,1,"",0,0)],yon=False,yazi=[(4.6,-.4,"Siyah nokta: başlangıç     Son okun ucu: bitiş")]),
 "P45":(_cizgi,(5.6,2.4)),
 "P47":tab(["Özellik","Sürat","Hız"],[["1. Yön bilgisi gerektirir.","Hayır","Evet"],["2. m/s birimiyle yazılabilir.","Evet","Evet"],["3. Bulmak için süre gerekir.","Hayır","Evet"],["4. Alınan yolla ilgilidir.","Evet","Hayır"]]),
 "P50":yollar([([(2,0),(2,5)],_G,"çıkış",(1.2,2.6)),([(2.6,5),(2.6,3)],_K,"iniş",(3.3,4))],5,6,gen=(3.6,3.7),nok=[(2,0,"başlangıç",0,-.4),(2.6,3,"dinlenme",.9,-.4)],yon=False,yazi=[(2.5,6.35,"1 kare = 1 m")]),
 "P52":tab(["Araç","Alınan yol","Yer değiştirme","Süre"],[["Taksi","9 km","6 km, doğu","20 dakika"],["Motosiklet","7 km","6 km, doğu","20 dakika"],["Bisiklet","7 km","5 km, batı","20 dakika"]]),
 "P53":yollar([([(1,1),(1,4),(5,4),(5,1)],_G,"",(0,0))],7,5,gen=(4.6,3.1),nok=[(1,1,"ev",0,-.5),(5,1,"market",0,-.5)],olcek="1 kare = 100 m"),
 "P55":defter("Bora'nın gezi günlüğü",["Otobüs göstergesi 70 km/h yazıyordu, hızımız buydu.","Kaleden çıkıp gezdik, yine kaleye döndük.","Üç saatte 9 km yol aldık.","Yer değiştirmemiz de 9 km oldu."],gen=(5.8,2.4),fs=10),
 "P58":tab(["Tur","Koşucunun izlediği yol","Süre"],[["1. tur","Pistte tam tur, başlangıca dönüş","2 dakika"],["2. tur","Pistte tam tur, başlangıca dönüş","3 dakika"],["3. tur","Pistin yarısı, karşı kenarda bitiş","2 dakika"]]),
 "P61":kartlar([("Ceylin'in cümlesi","Sürat ve hız aynı şeydir; ikisinin de birimi km/h'dir."),("Batu'nun cümlesi","Hız süratten farklıdır; hızın bir de yönü vardır.")],gen=(5.8,1.7),sar=26),
 "P63":yollar([([(1,3),(7,3)],_G,"feribot",(4,3.4)),([(1,3),(1,1),(7,1),(7,3)],_K,"otobüs",(4,.6))],8,4,gen=(5,2.7),nok=[(1,3,"Batı iskelesi",.4,.5),(7,3,"Doğu iskelesi",-.4,.5)],yon=False),
}
GEM={
 "P02":("Two panels side by side, close-up of a car dashboard. Panel 1: only one round analogue gauge with a red needle pointing to the middle of its scale (tick marks only, no numbers), nothing else on the dashboard. Panel 2: exactly the same round gauge with the needle at exactly the same position, and next to it a round compass with a two-coloured needle; the compass is clearly recognisable by its star-shaped rose, without letters. No text, no numbers, no map screen.",["1. araç: 72 km/h","2. araç: 72 km/h ve kuzey"]),
 "P04":("One wide panel, side view of a seaside walking path. Two joggers, a man in a green shirt and a woman in an orange shirt, run side by side in the same direction, both facing right, with the same body posture and exactly the same stride; the woman is only slightly in front so both are visible. Behind them a straight railing and the sea. No arrows, no other people.",[]),
 "P08":("Three panels side by side, front view of the same Ferris wheel with eight cabins in a fairground at the same evening; exactly ONE cabin is red, all others are white. A lamp post stands beside the wheel as a fixed reference. Panel 1: the red cabin is at the very bottom of the wheel. Panel 2: the red cabin is at the very top. Panel 3: the red cabin is again at the very bottom, in exactly the same place as in panel 1. No arrows, no numbers.",["1. an","2. an","3. an"]),
 "P12":("One panel, bird's-eye view of a green landscape with one smoothly curving road that starts at the bottom left, runs straight to the right, then bends in a wide quarter circle upward and continues straight to the top of the picture. The same small red car is shown at three positions on the road: first on the straight horizontal part with its front pointing right; second in the middle of the bend with its front pointing diagonally up-right; third on the straight vertical part with its front pointing to the top. Next to the first position a small star, next to the second a small triangle, next to the third a small circle. No arrows, no numbers.",[]),
 "P16":("Two panels side by side, top view of the same rectangular swimming pool with blue water and one lane rope. Panel 1: a swimmer with a yellow cap is at the RIGHT wall; a single dotted white wake line leads from the LEFT wall straight to the swimmer. Panel 2: a swimmer with a red cap is at the LEFT wall; a dotted white wake line starts at the left wall, reaches the right wall, turns there and comes back to the swimmer at the left wall, so two parallel dotted lines are visible. No arrows, no text.",["Sarı boneli","Kırmızı boneli"]),
 "P19":("One wide panel, side view of a water park. From one high platform on the left two slides start side by side. The first slide is a straight blue ramp that goes directly down to the right into a small pool. The second slide is a yellow tube that winds in three large loops and curves before it ends in the same pool right next to the end of the blue slide. A child in a red swimsuit sits at the start of the blue slide, a child in a green swimsuit sits at the start of the yellow tube. No arrows, no numbers.",[]),
 "P21":("One panel, side view of a green mountain with a small hut at the summit on the right side and a valley station at the foot on the left. A cable car line runs in one straight line from the valley station to the hut, with one red cabin on it. A brown hiking path starts at the same valley station and climbs in many wide zigzags to the same hut; one hiker with a backpack walks on the path. No arrows, no signs.",[]),
 "P24":("One wide panel, front view of a shopping centre hall. Two identical escalators run side by side at the same slope. On the left escalator a woman with a blue bag stands still and rides UP, facing the upper floor. On the right escalator a man with a grey hat stands still and rides DOWN, facing the lower floor. Both are at the same height in the middle of their escalators. No arrows, no signs, no text.",[]),
 "P30":("Two panels one above the other, side view of the same straight road with the same three trees in the background. Top panel: a yellow motorcycle and a blue truck are exactly side by side at the first tree, both facing right. Bottom panel: the motorcycle has reached the third tree at the right, the truck has only reached the second tree, both still facing right. No arrows, no road signs, no numbers.",["Üstte: başlangıç, altta: 5 saniye sonra"]),
 "P34":("One panel, cut-away view of a tall round lighthouse. Inside, a spiral staircase winds around the inner wall in five full turns from the entrance floor up to the lamp room. In the centre a glass lift shaft goes straight up from the same entrance floor to the same lamp room, with a small lift cabin at the bottom. A girl in a pink jacket stands at the first step of the stairs, a boy in a blue jacket stands inside the lift cabin. No arrows, no numbers.",[]),
 "P37":("Two panels side by side, top view of the same circular ice rink with a red dot painted at its left edge and a yellow dot painted at its right edge, exactly opposite. Panel 1: two skaters, one in green and one in purple, stand together at the red dot; the green skater faces along the upper half of the circle, the purple skater faces along the lower half. Panel 2: both skaters stand together at the yellow dot; a green curved track on the ice follows the upper half circle and a purple curved track follows the lower half circle, both from the red dot to the yellow dot, same length. No arrows, no numbers.",["Başlangıç","1 dakika sonra"]),
 "P40":("Two panels side by side. Panel 1: a boy in a blue shirt runs on an electric treadmill in a gym room; his position is exactly next to a potted plant on the floor. Panel 2: a boy in a red shirt runs on a straight park path; a row of identical benches stands along the path and he has already passed three of them. Both boys have the same running posture. No arrows, no numbers, no display screen visible.",["Mavi tişörtlü","Kırmızı tişörtlü"]),
 "P44":("Three panels side by side, side view of the same vertical wooden stick standing in the soil. The same green caterpillar is on the stick. Panel 1: the caterpillar is at the very bottom of the stick, on the soil level. Panel 2: the caterpillar is at the very top of the stick, head up. Panel 3: the caterpillar is exactly at the middle of the stick, head pointing down. The stick has a small red ribbon at its middle in all panels. No arrows, no numbers.",["1","2","3"]),
 "P48":("Three panels side by side, top view of a carpet with a toy railway track. Panel 1: a closed circular track with one toy locomotive. Panel 2: one long straight track with one toy locomotive at its left end. Panel 3: a U-shaped track with one toy locomotive at one end. The locomotive is identical in all panels. No arrows, no numbers.",["1","2","3"]),
 "P51":("One wide panel, bird's-eye view of a small neighbourhood. A white dog kennel stands at the left, a ball lies at the right. A straight dotted line of shoe prints of a girl leads from the kennel directly to the ball. A second dotted line of paw prints also starts at the kennel, winds in big curves around two trees and a flower bed, and also ends at the ball. The girl and her brown dog both stand at the ball. No arrows, no numbers.",[]),
 "P56":("One panel, front view of a schoolyard table with exactly these separate items: one toy car with a spring motor, one stopwatch with a blank face, one long measuring tape partly rolled (without numbers), one compass, one roll of coloured floor tape, one piece of chalk. Behind the table an empty flat schoolyard floor. No people, no arrows, no text.",[]),
 "P59":("Two panels side by side, top view of a roundabout seen from above. Panel 1: one white delivery van is on the ring of the roundabout at its south side, front pointing right. Panel 2: the same van is on the ring at its north side, exactly opposite, front pointing left. The central island with a fountain is identical in both panels. No arrows, no signs, no numbers.",["1. an: 30 km/h","2. an: 30 km/h"]),
 "P62":("One wide panel, side view of a calm river with a small harbour on each side. A long wooden rowing boat with four rowers is close to the right bank and faces right. High in the sky a single stork flies in the same direction, to the right, exactly above the boat. On a bridge in the background a cyclist rides to the LEFT. All three are clearly visible and well separated. No arrows, no numbers.",["Kayık: 3 m/s","Leylek: 12 m/s","Bisikletli: 3 m/s"]),
 "P64":("One panel, bird's-eye view of a small town map drawn as a picture: a fire station with a red roof at the lower left, a school with a blue roof at the upper right. Three roads connect them: one short road that is blocked in the middle by a fallen tree, one medium-long road along a park, and one very long road around a lake. A red fire engine stands in front of the fire station. No arrows, no text, no numbers.",[]),
}

T=[
q("model_okuma","KG12","görselli","kolay","Ekmek dağıtan Halil Usta, fırından çıkıp gölün çevresinden dolaşarak okula gidiyor. İzlediği yol krokide mavi oklarla gösterilmiştir. Oğlu, krokiye babasının yer değiştirmesini gösteren bir ok çizecektir.\n\n**Bu ok nereden başlayıp nerede bitmelidir?**",
 ["A'da başlayıp C'de bitmelidir.",("C'de başlayıp A'da bitmelidir.","İki ucu doğru bulur ama yönü ters alır; ok ilk konumdan son konuma çizilir."),("A'da başlayıp B'de bitmelidir.","Yolun yalnız ilk parçasını yer değiştirme sanır, son konumu dikkate almaz."),("A'da başlamalı, B'den geçip C'de bitmelidir.","İzlenen yolu çizer; bu, yer değiştirmeyi değil alınan yolu gösterir.")],
 "Yer değiştirme, ilk konumdan son konuma çizilen düz bir okla gösterilir. Halil Usta A'dan (fırın) başlamış, C'de (okul) durmuştur. Ok A'dan C'ye düz çizilir. B'den geçen kırık çizgi ise alınan yoldur.","P01","Başlangıç, ara ve bitiş noktaları yalnız krokide görülür."),
q("gorsel_yorumlama","KG9","görselli","kolay","Bir otomobil fabrikasında iki aracın gösterge panelleri karşılaştırılıyor. Araçlar o sırada test pistinde hareket ediyor.\n\n**Hangi aracın göstergelerinden hız bilgisi tam olarak okunabilir?**",
 ["Yalnız 2. aracın",("Yalnız 1. aracın","Süratgöstergesinin hızı verdiğini sanır; bu gösterge yön bildirmez."),("İki aracın da","72 km/h değerini hız için yeterli sayar, yön bilgisini aramaz."),("Hiçbir aracın","Hızın göstergeden okunamayacağını düşünür; pusula ile süratgöstergesi birlikte yeterlidir.")],
 "Hız, süratten farklı olarak yön bilgisi de içerir. 1. araçta yalnız süratgöstergesi vardır; 72 km/h sürattir. 2. araçta süratgöstergesinin yanında pusula da bulunur; araç kuzeye doğru 72 km/h ile gitmektedir. Büyüklük ve yön birlikte bilindiği için hız okunabilir.","P02","Panellerde hangi göstergelerin bulunduğu yalnız görselde görülür."),
q("karar","KG8","görselli","orta","Hava çekimi yapan bir ekip, düz bir hatta uçan dört drone'un kayıtlarını inceliyor. Ekip, hızı K drone'u ile aynı olan drone'u bulup ikisinin görüntülerini birleştirecektir.\n\n**Ekip hangi drone'u seçmelidir?**",
 ["N",("L","Göstergedeki değerin aynı olmasını yeterli sayar; L batıya uçmaktadır."),("M","Yönün aynı olmasını yeterli sayar; M'nin göstergesi 15 m/s'dir."),("L ya da N","Yalnız sürate bakar; süreleri ve yönleri karşılaştırmaz.")],
 "Hızların aynı olması için hem büyüklük hem yön aynı olmalıdır. K 12 m/s ile doğuya uçar. L'nin yönü, M'nin büyüklüğü farklıdır. N de 12 m/s ile doğuya uçar. Uçuş süresinin 8 dakika olması hızı değiştirmez; yalnız daha uzağa gitmesini sağlar.","P03","Göstergeler ve yönler yalnız tabloda verilir."),
q("oncullu","KG3","öncüllü","orta","Sahilde yan yana koşan iki sporcu, koşu boyunca birbirinden hiç ayrılmıyor. Koşu düz bir yolda yapılmaktadır.\n\n**Bu iki sporcunun**\n\nI. süratleri eşittir.\nII. hızlarının yönü aynıdır.\nIII. hızları eşittir.\n\n**yargılarından hangileri doğrudur?**",
 ["I, II ve III",("Yalnız I","Hızların farklı kişilerde eşit olamayacağını sanır, yönün aynı olduğunu dikkate almaz."),("I ve II","Sürat ve yön eşitken hızın da eşit olacağı sonucuna varamaz."),("II ve III","Sürat ile hızın birbirinden bağımsız olduğunu sanır; hızları eşitse süratleri de eşittir.")],
 "Sporcular hiç ayrılmadığına göre birim zamanda eşit yol alırlar, süratleri eşittir; I doğrudur. İkisi de aynı yöne bakmakta ve koşmaktadır; II doğrudur. Hem büyüklük hem yön aynı olduğu için hızları da eşittir; III de doğrudur.","P04","Sporcuların aynı yöne koştuğu yalnız görselden anlaşılır.",sira=True),
q("hata_bulma","KG4","görselli","orta","Beden eğitimi dersinde dört öğrencinin hareketleri matris tabloya kaydediliyor. Öğretmen tabloyu görür görmez, bir satırdaki ölçümlerin olamayacağını söylüyor.\n\n**Öğretmenin sözünü ettiği satır kime aittir?**",
 ["Bilge",("Rüya","İki değerin farklı olmasını hata sanır; dolambaçlı yolda alınan yol daha büyüktür."),("Kerem","İki değerin eşit olamayacağını düşünür; düz yolda tek yönde gidince eşit olurlar."),("Mina","120 m koşan birinin yer değiştirmesinin sıfır olamayacağını sanır; başladığı yere dönmüştür.")],
 "Yer değiştirme, iki konum arasındaki en kısa uzaklıktır; alınan yoldan büyük olamaz. Bilge'nin satırında alınan yol 40 m, yer değiştirme 55 m yazmaktadır. Düz yolda ikisi eşit, tam turda yer değiştirme sıfır, dolambaçlı yolda alınan yol daha büyük olur.","P05","Alınan yol ve yer değiştirme değerleri yalnız tabloda bulunur."),
q("neden_sonuc","KG17","bağlam","kolay","Hava durumu sunucusu, haritanın önünde şöyle diyor: \"Yarın kıyılarda rüzgâr, güneyden kuzeye doğru saatte 40 kilometre ile esecek.\" Ardından ekrana \"Rüzgârın hızı\" yazısı geliyor.\n\n**Yazıda \"sürat\" yerine \"hız\" denmesinin nedeni hangisidir?**",
 ["Rüzgârın hangi yöne estiğinin de söylenmesi",("Rüzgârın çok kuvvetli esecek olması","Hızı yüksek sürat anlamında kullanır; hızı süratten ayıran, değerin büyüklüğü değildir."),("Değerin saatte kilometre ile verilmesi","km/h biriminin yalnız hıza ait olduğunu sanır; sürat de bu birimle yazılır."),("Rüzgârın gözle görülemeyen bir şey olması","Kavram seçimini hareket eden şeyin türüne bağlar; bu, iki kavramı ayırmaz.")],
 "Sürat yalnız hareketin ne kadar çabuk olduğunu, hız ise bunun yanında yönünü de bildirir. Sunucu hem 40 km/h değerini hem de güneyden kuzeye doğru yönünü söylemiştir. İkisi birlikte verildiği için 'hız' demek doğrudur."),
q("varsayim","KG5","görselli","orta","Üç izci, kamptan göle üç farklı yoldan gidecektir. İzciler aynı anda yola çıkıyor ve hepsi yol boyunca aynı süratle yürüyor.\n\n**Göle ilk hangi yolu seçen izci ulaşır ve neden?**",
 ["2. yolu seçen; aldığı yol en kısadır.",("1. yolu seçen; yer değiştirmesi en kısadır.","Yer değiştirmelerin farklı olduğunu sanır; üçü de aynı iki nokta arasında gider."),("3. yolu seçen; aldığı yol en uzundur.","Uzun yol alanın daha süratli olduğunu düşünür; süratler eşit verilmiştir."),("Üçü birlikte ulaşır; yer değiştirmeleri eşittir.","Varış süresini yer değiştirmeye bağlar; süratler eşitken süreyi alınan yol belirler.")],
 "Üç izcinin başlangıcı ve bitişi aynı olduğundan yer değiştirmeleri eşittir. Süratleri eşit olduğu için kısa yolu seçen önce ulaşır. 2. yol kamptan göle düz gider ve en kısadır. 1 ve 3. yollar dolanarak gittiği için daha uzundur.","P07","Yolların biçimi ve uzunluğu yalnız planda görülür."),
q("gorsel_yorumlama","KG16","görselli","kolay","Lunaparkta dönme dolaba binen Açelya, kırmızı kabindedir. Annesi dolap dönerken aynı yerden üç fotoğraf çekiyor.\n\n**Açelya'nın yer değiştirmesi hangi iki an arasında sıfırdır?**",
 ["1. an ile 3. an arasında",("1. an ile 2. an arasında","Kabinin yalnız yukarı çıkmasını önemsiz sayar; en alttan en üste gelince konum değişmiştir."),("2. an ile 3. an arasında","Dolabın yarım tur atmasını başa dönüş sanır; kabin üstten alta inmiştir."),("Hiçbir an arasında","Dolap döndüğü için yer değiştirmenin olması gerektiğini sanır, alınan yolla karıştırır.")],
 "Yer değiştirme yalnız ilk ve son konuma bağlıdır. 1. ve 3. anda kırmızı kabin en alttadır, yani aynı yerdedir; yer değiştirme sıfırdır. Bu arada Açelya bir tam tur atmış, alınan yol sıfır olmamıştır. 2. anda ise kabin en üsttedir.","P08","Kırmızı kabinin her andaki yeri yalnız görselde görülür."),
q("hata_bulma","KG4","görselli","kolay","Yaren, sürat ile hızı karşılaştırmak için iç içe iki daire çiziyor. Ortak özellikleri dairelerin kesiştiği yere, farklı olanları dışta kalan bölümlere yazıyor.\n\n**Yaren hangi özelliği yanlış bölüme yazmıştır?**",
 ["3. özelliği",("1. özelliği","Alınan yolun hızla ilgili olduğunu sanır; sürat birim zamandaki alınan yoldur."),("2. özelliği","Zamanın yalnız sürat için gerektiğini düşünür; ikisi de zamanla ilgilidir."),("4. özelliği","Yer değiştirmenin süratle ilgili olduğunu sanır; hız birim zamandaki yer değiştirmedir.")],
 "Kesişim bölgesinde iki kavramda da bulunan özellikler yer alır. Yön ise yalnız hızda vardır; sürat yön bildirmez. Bu yüzden 3. özellik yalnız 'Hız' bölümüne yazılmalıydı. Zaman ikisi için de gerekir; alınan yol süratin, yer değiştirme hızın özelliğidir.","P09","Özelliklerin hangi bölüme yazıldığı yalnız çizimde görülür.",sira=True),
q("gerekli_bilgi","KG9","uzun şıklı","orta","Kontrol kulesi, sisli havada bir pilota şunu soruyor: \"Hızınızı bildirin.\" Pilot \"800 km/h.\" cevabını veriyor. Kule görevlisi bu cevabı yetersiz buluyor.\n\n**Görevlinin cevabı yetersiz bulmasının nedeni hangisidir?**",
 ["Pilot yalnız süratini söylemiş, uçağın hangi yöne gittiğini bildirmemiştir.",("Pilot değeri m/s yerine km/h ile söylemiş, bu birim hız için kullanılamaz.","Birimin iki kavramı ayırdığını sanır; m/s ve km/h ikisi için de kullanılır."),("Pilot yalnız hızını söylemiş, uçağın süratini ayrıca bildirmemiştir.","Kavramları ters kullanır; 800 km/h tek başına sürattir."),("Pilot yer değiştirmeyi söylemiş, uçağın aldığı yolu bildirmemiştir.","km/h değerini uzunluk sanır; pilot ne yol ne yer değiştirme söylemiştir.")],
 "800 km/h, uçağın birim zamanda ne kadar yol aldığını bildirir; bu sürattir. Hız için yön de söylenmelidir: örneğin 'doğuya doğru 800 km/h'. Sisli havada kule, uçağın nereye gittiğini bilmek zorundadır. Birim doğrudur; sürat ve hız aynı birimlerle yazılır."),
q("karsilastirma","KG1","uzun şıklı","zor","Bir depoda iki robot, başlangıç noktalarından aynı anda çıkıyor ve 1 dakika sonra aynı anda duruyor. İzledikleri yollar kareli zemine boyanmıştır.\n\n**Robotların 1 dakikalık hareketi için hangisi doğrudur?**",
 ["Süratleri eşittir; hızının büyüklüğü daha fazla olan mavi robottur.",("Hızları eşittir; sürati daha fazla olan mavi robottur.","Kavramları yer değiştirir; eşit olan alınan yollar, farklı olan yer değiştirmelerdir."),("Süratleri eşittir; aynı sürede durdukları için hızları da eşittir.","Sürat eşitliğinin hız eşitliği anlamına geldiğini sanır; bitiş noktalarının uzaklığına bakmaz."),("Süratleri eşittir; hızının büyüklüğü daha fazla olan kırmızı robottur.","Çok dönen robotun daha hızlı olduğunu düşünür; kırmızı robot başlangıcına yakın bitirmiştir.")],
 "Mavi robot 4 + 2 = 6 kare, kırmızı robot 2 + 1 + 2 + 1 = 6 kare yol almıştır. Süreler eşit olduğundan süratleri eşittir. Kırmızı robot başlangıcından yalnız 2 kare uzakta durmuştur, mavi robot ise daha uzakta bitirmiştir. Aynı sürede yer değiştirmesi büyük olan mavi robotun hızı daha büyüktür.","P11","Yolların kare sayısı ve bitiş yerleri yalnız çizimden bulunur."),
q("gorsel_yorumlama","KG2","görselli","orta","Bir araba, manzaralı bir yolda ilerlerken helikopterden görüntüleniyor. Arabanın süratgöstergesi yol boyunca hep 40 km/h gösteriyor. Arabanın üç andaki yeri yıldız, üçgen ve daire ile işaretlenmiştir.\n\n**Bu üç anda arabanın sürati ve hızı için hangisi doğrudur?**",
 ["Sürati değişmemiş, hızı değişmiştir.",("Sürati ve hızı değişmemiştir.","Göstergenin aynı kalmasını hız için de yeterli sayar, yolun dönüşünü dikkate almaz."),("Sürati değişmiş, hızı değişmemiştir.","Kavramları ters kullanır; gösterge süratin aynı kaldığını bildirir."),("Sürati ve hızı değişmiştir.","Yön değişince süratin de değişeceğini sanır; gösterge hep 40 km/h'dir.")],
 "Süratgöstergesi hep 40 km/h olduğundan sürat değişmemiştir. Araba yıldızda sağa, üçgende çapraz, dairede ise yukarı doğru gitmektedir. Hareketin yönü değiştiği için hız da değişmiştir. Hızın aynı kalması için hem değerin hem yönün aynı kalması gerekir.","P12","Arabanın her işarette hangi yöne gittiği yalnız görselde görülür."),
q("siniflama","KG8","görselli","kolay","Birim avı oyununda öğrenciler, altı karttan yalnız sürat ve hız için kullanılabilenleri topluyor. Yanlış kart toplayan oyuncu puan kaybediyor.\n\n**Puan kaybetmek istemeyen oyuncu hangi kartları toplamalıdır?**",
 ["2 ve 4",("1 ve 3","Yol ve zaman birimlerini ayrı ayrı seçer; sürat biriminde ikisi birlikte bulunur."),("2, 4 ve 5","Newtonu da hareket birimi sanır; N kuvvet birimidir."),("Yalnız 4","km/h'nin yalnız araçların göstergesinde kullanıldığını sanır, birim saymaz.")],
 "Sürat ve hız, birim zamandaki uzunlukla ilgilidir; birimlerinde hem uzunluk hem zaman bulunur. Bu yüzden km/h (2. kart) ve m/s (4. kart) toplanır. m uzunluk, s zaman, N kuvvet, kg kütle birimidir.","P13","Kartlardaki birimler yalnız görselde yazar."),
q("gorus_degerlendirme","KG18","bağlam","orta","Futbol antrenmanından sonra üç arkadaş, sahanın çevresinde tam bir tur atıp başladıkları yerde duruyor.\nMetehan: \"Hem yol aldık hem yer değiştirdik.\"\nSarp: \"Yol aldık ama yer değiştirmemiz sıfır.\"\nEgemen: \"Aynı yere döndüğümüz için aldığımız yol da sıfır.\"\n\n**Kimin söylediği doğrudur?**",
 ["Yalnız Sarp",("Yalnız Metehan","Hareket eden herkesin yer değiştirdiğini sanır; ilk ve son konum aynıdır."),("Yalnız Egemen","Alınan yolu iki konum arasındaki uzaklık sanır; tur boyunca yol alınmıştır."),("Metehan ve Sarp","İkisinin de 'yol aldık' demesine bakar; yer değiştirme için söyledikleri zıttır.")],
 "Alınan yol, hareket boyunca izlenen yolun tamamıdır; sahanın çevresi kadar yol alınmıştır. Yer değiştirme ise ilk ve son konum arasındaki değişikliktir. Başladıkları yerde durdukları için yer değiştirme sıfırdır. İki bilgiyi de doğru söyleyen Sarp'tır."),
q("karsilastirma","KG15","görselli","zor","Düz bir metro hattında iki tren, hattın iki ucundan aynı anda yola çıkıyor. Duraklar arasındaki uzaklıklar eşittir ve trenler hiç durmadan ilerliyor. Tabelada durakların yanında trenlerin geçiş saatleri yazıyor.\n\n**Bu iki tren için hangisi doğrudur?**",
 ["Süratleri eşit, hızları farklıdır.",("Süratleri ve hızları eşittir.","Aynı yolu aynı sürede almalarını hız için de yeterli sayar; yönleri zıttır."),("Süratleri farklı, hızları eşittir.","İki kavramı yer değiştirir; eşit olan süratlerdir."),("Süratleri ve hızları farklıdır.","Farklı duraklardan başladıkları için süratlerin de farklı olduğunu sanır; yol ve süre eşittir.")],
 "Mavi tren Liman'dan Stadyum'a, kırmızı tren Stadyum'dan Liman'a gitmiştir. İkisi de aynı uzunluktaki yolu 08.00 ile 08.12 arasında, 12 dakikada almıştır; süratleri eşittir. Hareket yönleri zıt olduğu için hızları farklıdır.","P15","Trenlerin yönü, durakları ve saatleri yalnız tabelada verilir."),
q("karsilastirma","KG2","görselli","kolay","Yüzme kursunda iki öğrenci aynı havuzun sol duvarından başlıyor. Biri antrenmanı sağ duvarda, öteki yine sol duvarda bitiriyor. Suda bıraktıkları izler noktalı çizgilerle belirgindir.\n\n**Hangi yüzücünün aldığı yol, yer değiştirmesine eşittir?**",
 ["Yalnız sarı bonelinin",("Yalnız kırmızı bonelinin","Gidiş ile dönüşün eşit olmasını yol ile yer değiştirmenin eşitliği sanır; yer değiştirmesi sıfırdır."),("İki yüzücünün de","Düz çizgide yüzmeyi yeterli sayar; kırmızı boneli geri dönmüştür."),("İki yüzücünün de değildir","Alınan yolun her zaman yer değiştirmeden büyük olduğunu sanır; düz ve tek yönde eşittir.")],
 "Alınan yol ile yer değiştirme, cisim düz bir çizgide hep aynı yönde giderse eşit olur. Sarı boneli soldan sağa bir kez yüzmüştür; aldığı yol da yer değiştirmesi de havuzun boyu kadardır. Kırmızı boneli geri dönmüştür: yolu iki havuz boyu, yer değiştirmesi sıfırdır.","P16","Yüzücülerin izlediği yol yalnız sudaki izlerden anlaşılır."),
q("veri_yorumlama","KG15","görselli","orta","Bir yelken yarışından önce P, R, S ve T kıyılarındaki rüzgârlar haritaya işleniyor. Oklar rüzgârın estiği yönü, sayılar gösterge değerini bildiriyor.\n\n**Hangi iki kıyıda rüzgârların süratleri eşit, hızları farklıdır?**",
 ["P ve S",("S ve T","Yönlerin aynı olmasına bakar; bu kıyılarda değerler 20 ve 15 km/h'dir."),("P ve R","Yönlerin farklı olduğunu görür ama değerleri karşılaştırmaz: 20 ve 35 km/h."),("R ve T","Yönü ve değeri farklı olan ikiliyi seçer; süratlerin de eşit olması istenmiştir.")],
 "Süratlerin eşit olması için sayılar aynı olmalıdır; bu koşulu yalnız P ve S (20 km/h) sağlar. P'de rüzgâr doğuya, S'de batıya eser. Yönleri farklı olduğu için hızları da farklıdır. S ile T aynı yönde eser ama süratleri eşit değildir.","P17","Rüzgârların yönü ve değeri yalnız haritada görülür."),
q("oncullu","KG14","öncüllü","kolay","Kavram defterine \"Sürat ve hızın benzerlikleri\" başlığını atan Nisa, altına üç cümle yazıyor. Öğretmeni cümleleri tek tek değerlendiriyor.\n\n**Nisa'nın yazdığı**\n\nI. İkisi de m/s birimiyle ifade edilebilir.\nII. İkisini bulmak için de geçen süre bilinmelidir.\nIII. İkisi de hareketin yönünü bildirir.\n\n**cümlelerinden hangileri doğrudur?**",
 ["I ve II",("Yalnız I","Sürenin yalnız sürat için gerektiğini sanır; hız da birim zamana göre bulunur."),("I ve III","Süratin de yön bildirdiğini düşünür, süreyi benzerlik saymaz."),("I, II ve III","Yön bilgisinin yalnız hıza ait olduğunu gözden kaçırır.")],
 "Sürat birim zamandaki alınan yol, hız birim zamandaki yer değiştirmedir. İkisi de m/s ya da km/h ile yazılır (I) ve ikisi için de süre gerekir (II). Yön bilgisi yalnız hızda vardır; bu bir benzerlik değil farklılıktır (III yanlış).",sira=True),
q("karsilastirma","KG3","uzun şıklı","zor","Su parkında kırmızı mayolu Ada ile yeşil mayolu Efe, aynı platformdan aynı anda kaymaya başlıyor. İkisi havuza aynı anda ulaşıyor. Kaydırakların biçimi farklıdır.\n\n**Çocukların kayma süresince hareketleri için hangisi doğrudur?**",
 ["Efe'nin sürati daha büyüktür; hızlarının büyüklüğü ise eşittir.",("Ada'nın sürati daha büyüktür; hızlarının büyüklüğü ise eşittir.","Düz kaydırağın daha süratli olduğunu sanır; aynı sürede daha uzun yolu Efe almıştır."),("Süratleri eşittir; Efe'nin hızının büyüklüğü ise daha fazladır.","Aynı anda ulaşmayı sürat eşitliği sanır, uzun yolu hızla ilişkilendirir."),("Süratleri eşittir; hızlarının büyüklüğü de birbirine eşittir.","Sürelerin ve bitişin aynı olmasını yeterli sayar, alınan yolların farkını görmez.")],
 "Ada düz, Efe kıvrımlı kaydıraktan iner; Efe'nin aldığı yol daha uzundur. Süreler eşit olduğundan birim zamanda daha çok yol alan Efe'nin sürati daha büyüktür. İkisi de aynı platformdan aynı havuza gittiği için yer değiştirmeleri ve bu yüzden hızlarının büyüklüğü eşittir.","P19","Kaydırakların düz ve kıvrımlı oluşu yalnız görselde görülür."),
q("hata_bulma","KG12","görselli","orta","Berfin, sürat ve hız konusunu kavram haritasıyla özetliyor. Haritadaki bağlantıları numaralandırmıştır. Kardeşi kitabına bakınca iki bağlantının yanlış kutulara gittiğini görüyor.\n\n**Hangi bağlantıların uçları birbiriyle değiştirilmelidir?**",
 ["1 ve 2",("1 ve 3","Yön bilgisinin sürate ait olduğunu sanır; 3. bağlantı doğrudur."),("2 ve 3","Yön bilgisi ile alınan yolun yer değiştirmesi gerektiğini düşünür; hız yön içerir."),("3 ve 4","m/s ve km/h'nin hızın birimi olamayacağını sanır; 4. bağlantı doğrudur.")],
 "Sürat birim zamandaki alınan yoldur, hız ise birim zamandaki yer değiştirmedir. Haritada 1. bağlantı sürati yer değiştirmeye, 2. bağlantı hızı alınan yola götürmektedir; bu ikisi yer değiştirmelidir. Hızın yön içerdiği ve m/s ile yazıldığı doğrudur.","P20","Bağlantıların hangi kutuları birleştirdiği yalnız haritada görülür."),
q("gorsel_yorumlama","KG2","görselli","kolay","Yamaçtaki dağ evine Kamil teleferikle, ablası ise yürüyüş yolundan gidiyor. İkisi de vadideki istasyondan yola çıkmıştır.\n\n**Dağ evine ulaştıklarında iki kardeş için hangisi doğrudur?**",
 ["Yer değiştirmeleri eşit, aldıkları yollar farklıdır.",("Yer değiştirmeleri farklı, aldıkları yollar eşittir.","İki kavramı ters kullanır; aynı olan ilk ve son konumlardır."),("Hem yer değiştirmeleri hem aldıkları yollar eşittir.","Aynı yere varmayı aynı yolu almak sanır; yürüyüş yolu zikzaklıdır."),("Hem yer değiştirmeleri hem aldıkları yollar farklıdır.","Farklı yoldan gidince yer değiştirmenin de değişeceğini düşünür.")],
 "Yer değiştirme yalnız ilk ve son konuma bağlıdır. İki kardeş de istasyondan başlayıp dağ evine varmıştır, yer değiştirmeleri eşittir. Teleferik düz bir hat izler, yürüyüş yolu ise zikzaklar çizer; bu yüzden ablanın aldığı yol daha uzundur.","P21","Teleferiğin düz, yolun zikzaklı olduğu yalnız görselde görülür."),
q("karar","KG8","görselli","zor","Kodlama yarışmasında oyuncular, bir kaplumbağa çiziciyi kareli zeminde yürütüyor. Görev kartında \"Yer değiştirmen doğuya doğru 3 kare olsun.\" yazıyor. Zeminde sağ taraf doğudur.\n\n**Hangi oyuncuların çizimi görevi yerine getirir?**",
 ["1 ve 3",("2 ve 3","Doğuya 3 kare gidilmesine bakar; 2. çizim başlangıcından 2 kare de yukarıda bitmiştir."),("1 ve 4","Biçimlerinin aynı olmasına bakar; 4. çizim başlangıcının 3 kare batısında bitmiştir."),("Yalnız 3","Dolanarak gidilince yer değiştirmenin değişeceğini sanır; yalnız ilk ve son konum önemlidir.")],
 "Yer değiştirme için başlangıç ile bitiş karşılaştırılır. 1. çizim yukarı çıkıp dolansa da başlangıcının 3 kare doğusunda bitmiştir; 3. çizim de düz gidip 3 kare doğuda bitmiştir. 2. çizim ayrıca 2 kare yukarıdadır. 4. çizim ise 3 kare batıda bitmiştir.","P22","Çizimlerin başlangıç ve bitiş yerleri yalnız kareli zeminde görülür."),
q("tanim","KG14","bağlam","kolay","Bir büyüklük, birim zamandaki yer değiştirmeyi ve hareketin yönünü birlikte bildiriyor.\n\n**Bu büyüklük hangisidir?**",
 ["Hız",("Sürat","Birim zaman ifadesine bakar; sürat alınan yolla ilgilidir ve yön bildirmez."),("Alınan yol","Yer değiştirme ile alınan yolu karıştırır; alınan yol zamana göre tanımlanmaz."),("Kuvvet","Yön bildiren her büyüklüğü aynı sanır; kuvvet zamandaki yer değiştirmeyi anlatmaz.")],
 "Birim zamandaki yer değiştirmeye hız denir. Hız hem büyüklük hem yön bildirir. Sürat ise birim zamandaki alınan yoldur; yön bilgisi içermez.",baglam=False),
q("gorsel_yorumlama","KG3","görselli","orta","Alışveriş merkezindeki iki yürüyen merdiven aynı modeldir ve göstergelerinde aynı değer yazar. Bu iki kişi basamaklarda kıpırdamadan durmaktadır.\n\n**Kadın ile erkeğin hareketi için hangisi söylenebilir?**",
 ["Süratleri eşit, hızlarının yönü farklıdır.",("Süratleri farklı, hızlarının yönü aynıdır.","İnişin çıkıştan daha süratli olduğunu sanır, yönleri de karşılaştırmaz."),("İkisinin de sürati ve hızı sıfırdır.","Basamakta kıpırdamadan durmayı hareketsizlik sanır; merdiven onları taşımaktadır."),("Süratleri ve hızları birbirine eşittir.","Aynı model merdiveni hız eşitliği için yeterli sayar; biri yukarı, öteki aşağı gider.")],
 "Merdivenlerin göstergeleri aynı olduğundan iki kişi de birim zamanda eşit yol alır, süratleri eşittir. Kadın yukarı, erkek aşağı doğru taşınmaktadır. Hareket yönleri farklı olduğu için hızları eşit değildir.","P24","Kişilerin hangi yöne taşındığı yalnız görselden anlaşılır."),
q("gerekli_bilgi","KG9","görselli","orta","Bisikletiyle göl çevresinde gezen Tunahan'ın bisiklet bilgisayarında dört gösterge vardır. Tunahan bir yerde durup o ana kadarki yer değiştirmesinin büyüklüğünü öğrenmek istiyor.\n\n**Tunahan hangi göstergeye bakmalıdır?**",
 ["2. göstergeye",("1. göstergeye","Tekerleğin aldığı toplam yolu yer değiştirme sanır; bu, alınan yoldur."),("3. göstergeye","km/h birimli değeri uzunluk sanır; bu gösterge sürati bildirir."),("4. göstergeye","Yolculuğun ne kadar sürdüğüne bakar; süre, konum değişimini göstermez.")],
 "Yer değiştirmenin büyüklüğü, başlangıç ile son konum arasındaki düz uzaklıktır. 2. göstergede 'başlangıca düz uzaklık' yazar. 1. gösterge alınan yolu, 3. gösterge sürati, 4. gösterge süreyi verir. Yol kıvrımlı olduğu için alınan yol (6 km) yer değiştirmeden (4 km) büyüktür.","P25","Göstergelerin hangi bilgiyi verdiği yalnız ekranda yazar.",sira=True),
]

T+=[
q("oncullu","KG15","öncüllü","zor","Hilal üç gün boyunca evden okula yürüyerek gidiyor. Her gün aynı evden çıkıp aynı okul kapısında duruyor. İzlediği yolu ve süreyi tabloya yazıyor.\n\n**Tablodaki kayıtlara göre Hilal'in**\n\nI. pazartesi ve çarşamba hızlarının büyüklüğü eşittir.\nII. pazartesi ve çarşamba süratleri eşittir.\nIII. salı günkü sürati pazartesi günkünden büyüktür.\n\n**ifadelerinden hangileri doğrudur?**",
 ["I ve III",("Yalnız III","Yollar farklı olunca hızların da farklı olacağını sanır; ev ile okulun yeri değişmemiştir."),("I ve II","Sürelerin eşit olmasını sürat eşitliği için yeterli sayar; çarşamba günü daha uzun yol alınmıştır."),("II ve III","Süratleri süreye göre karşılaştırır, çarşamba günkü 1200 m'yi gözden kaçırır.")],
 "Ev ve okul aynı olduğu için üç günün yer değiştirmesi eşittir. Pazartesi ve çarşamba süreler de eşittir (15 dakika); hızların büyüklüğü eşit olur, I doğrudur. Çarşamba aynı sürede daha uzun yol alınmıştır, süratler farklıdır, II yanlıştır. Salı aynı yol daha kısa sürede alınmıştır, sürat daha büyüktür, III doğrudur.","P26","Yol ve süre değerleri yalnız tabloda bulunur.",sira=True),
q("varsayim","KG5","uzun şıklı","zor","Postacı Rıfat Bey, köyden kasabaya düz bir yoldan gidip mektupları bırakıyor ve aynı yoldan köye dönüyor. Ertesi gün kasabaya yine aynı yoldan gidiyor ama bu kez geceyi kasabada geçiriyor.\n\n**İkinci günün hareketi, ilk günle karşılaştırılınca hangisi söylenir?**",
 ["Aldığı yol yarıya inmiş, yer değiştirmesi ise sıfırken köy-kasaba arası kadar olmuştur.",("Aldığı yol yarıya inmiş, yer değiştirmesi de buna bağlı olarak yarıya inmiştir.","İki büyüklüğün birlikte azalıp arttığını sanır; ilk gün yer değiştirme sıfırdır."),("Aldığı yol aynı kalmış, yer değiştirmesi ise sıfırken köy-kasaba arası kadar olmuştur.","Dönüş yolunu alınan yola katmaz; ilk gün aynı yol iki kez alınmıştır."),("Aldığı yol yarıya inmiş, yer değiştirmesi ise köy-kasaba arası kadarken sıfır olmuştur.","Yolu doğru bulur ama yer değiştirmenin hangi gün sıfır olduğunu karıştırır.")],
 "İlk gün Rıfat Bey gitmiş ve dönmüştür; alınan yol, köy-kasaba arasının iki katı, yer değiştirme sıfırdır. İkinci gün yalnız gitmiştir; alınan yol bu uzaklık kadardır, yani yarıya inmiştir. Son konumu kasaba olduğu için yer değiştirmesi artık sıfır değildir."),
q("oncullu","KG16","öncüllü","zor","Duvar saatinin yelkovanının ucuna bir yıldız yapıştırılmıştır. Saat tam on biri gösterirken Kuzey, yıldızın hareketini izlemeye başlıyor.\n\n**Yıldızın hareketiyle ilgili**\n\nI. İlk 15 dakika ve ilk 45 dakika sonundaki yer değiştirmelerinin büyüklüğü eşittir.\nII. İlk 15 dakikada ve ilk 45 dakikada aldığı yollar eşittir.\nIII. 60 dakikanın sonunda yer değiştirmesi sıfırdır.\n\n**çıkarımlarından hangileri doğrudur?**",
 ["I ve III",("Yalnız III","45 dakikada daha çok döndüğü için yer değiştirmenin de büyük olduğunu sanır."),("I ve II","Yer değiştirme eşitliğini alınan yol için de geçerli sayar; 45 dakikada üç kat yol alınır."),("II ve III","Üç ile dokuzun karşılıklı olmasını yol eşitliği sanır, yer değiştirmeleri karşılaştırmaz.")],
 "Yıldız başta 12'dedir. 15 dakika sonra 3'ün, 45 dakika sonra 9'un üzerindedir. 3 ve 9, 12'ye eşit uzaklıktadır; I doğrudur. 45 dakikada çeyrek turun üç katı yol alınır; II yanlıştır. 60 dakikada bir tam tur atıp 12'ye döner; III doğrudur.","P28","Yıldızın saat üzerindeki yeri görselden belirlenir.",sira=True),
q("veri_yorumlama","KG1","görselli","orta","Üç oyuncak otobüs, düz şeritlerde aynı anda harekete başlıyor. 10 saniye sonra üçü de aynı anda durduruluyor. Şeritlerdeki çizgiler eşit aralıklıdır.\n\n**Otobüslerin süratleri büyükten küçüğe nasıl sıralanır?**",
 ["L > M > K",("K > L > M","Son konumlarının ne kadar sağda olduğuna bakar, ne kadar yol aldıklarını saymaz."),("K > M > L","Alınan yolları doğru bulur ama küçükten büyüğe doğru sıralar."),("L > K > M","Sola giden M'nin süratini en küçük sayar; sürat yöne bağlı değildir.")],
 "Süreler eşit olduğu için daha çok yol alanın sürati daha büyüktür. Kesikli kutudan dolu kutuya K 4, L 12, M 8 aralık ilerlemiştir. Sıralama L > M > K olur. M'nin sola gitmesi hızının yönünü değiştirir ama süratini karşılaştırmayı etkilemez.","P29","Otobüslerin ilk ve son yerleri yalnız çizimde görülür."),
q("karsilastirma","KG3","görselli","kolay","Yol kenarındaki kamera, yan yana duran bir motosiklet ile kamyonu iki kez görüntülüyor. Araçlar düz yolda ilerlemektedir.\n\n**Bu 5 saniyelik harekette araçlar için hangisi doğrudur?**",
 ["Motosikletin hem sürati hem hızının büyüklüğü daha fazladır.",("Kamyonun hem sürati hem hızının büyüklüğü daha fazladır.","Büyük aracın daha süratli olduğunu düşünür; kamyon daha geride kalmıştır."),("Süratleri farklıdır ama hızlarının büyüklükleri eşittir.","Aynı yöne gitmelerini hız eşitliği sayar; yer değiştirmeleri farklıdır."),("Süratleri eşittir ama hızlarının büyüklükleri farklıdır.","Aynı süre hareket etmelerini sürat eşitliği sanır; aldıkları yollar farklıdır.")],
 "İki araç aynı yerden başlamış, 5 saniyede motosiklet üçüncü, kamyon ikinci ağaca ulaşmıştır. Motosiklet aynı sürede daha uzun yol aldığından sürati büyüktür. Yol düz olduğu için yer değiştirmesi de daha büyüktür; hızının büyüklüğü de fazladır.","P30","Araçların hangi ağaca ulaştığı yalnız görselde görülür."),
q("genelleme","KG10","bağlam","zor","Oğuz, \"İki kişiden daha uzun yol alanın yer değiştirmesi de her zaman daha büyüktür.\" diyor. Arkadaşları bu genellemeyi bozan bir örnek arıyor.\n\n**Hangi örnek Oğuz'un genellemesini çürütür?**",
 ["Sahada iki tam tur atan antrenör ve sahanın bir ucundan karşı ucuna yürüyen hakem",("Düz yolda 100 m yürüyen Aliye ve aynı yolda aynı yönde 60 m yürüyen Feride","Yolu uzun olanın yer değiştirmesi de büyüktür; bu örnek genellemeye uyar."),("Düz koridorda 30 m giden temizlik robotu ve aynı koridorda 30 m giden başka bir robot","Yollar eşittir; genelleme, yolları farklı olan iki kişiyle ilgilidir."),("Duvar dibinde kıpırdamadan oturan kedi ve bahçenin bir ucundan öbür ucuna koşan köpek","Yolu uzun olan köpeğin yer değiştirmesi de büyüktür; bu örnek genellemeyi destekler.")],
 "Genellemeyi çürütmek için uzun yol alıp az yer değiştiren biri gerekir. Antrenör iki tur atarak hakemden daha uzun yol alır ama başladığı yere döndüğü için yer değiştirmesi sıfırdır. Hakemin yolu kısa, yer değiştirmesi ise sıfırdan büyüktür. Öteki örneklerde yol ile yer değiştirme birlikte büyür ya da yollar eşittir."),
q("siniflama","KG8","görselli","kolay","Trafik merkezine aynı araçla ilgili dört mesaj geliyor. Görevli, bilgisayara aracın hızını yazmak zorundadır ve yalnız bir mesaj kullanabilir.\n\n**Görevli hangi mesajı kullanmalıdır?**",
 ["3. mesajı",("1. mesajı","Sürati hız sanır; mesajda aracın yönü yoktur."),("2. mesajı","Yön bilgisini hız için yeterli sayar; ne kadar çabuk gittiği yazmaz."),("4. mesajı","Yol ve sürenin birlikte verilmesine bakar; yön bilgisi bulunmaz.")],
 "Hız yazabilmek için hem büyüklük hem yön gerekir. 1. mesaj yalnız sürati, 2. mesaj yalnız yönü bildirir. 4. mesajda alınan yol ve süre vardır, yön yoktur. 3. mesaj aracın kuzeye doğru 80 km/h ile gittiğini söyler; hız bilgisi tamdır.","P32","Mesajlardaki bilgiler yalnız kartlarda yazar.",sira=True),
q("karar","KG18","uzun şıklı","zor","Bir belgesel yapımcısı, izleyicilere \"Sürat hiç değişmese de hız değişebilir.\" bilgisini tek bir sahneyle göstermek istiyor. Ekibi dört sahne öneriyor.\n\n**Yapımcı hangi sahneyi çekmelidir?**",
 ["Düz pistte 5 m/s ile koşan atletin geri dönüp yine 5 m/s ile koşması",("Düz pistte 5 m/s ile koşan atletin aynı yönde 8 m/s ile koşmaya başlaması","Hız değişir ama sürat de değişmiştir; bilginin ilk yarısı gösterilmez."),("Düz pistte iki atletin yan yana, aynı yönde ve 5 m/s ile koşması","Sürat de hız da değişmez; sahnede yön değişikliği yoktur."),("Düz pistte koşan atletin yavaşlayıp bitiş çizgisinde durması","Sürat azalarak sıfır olur; süratin sabit kalması koşulu bozulur.")],
 "Sahnede sürat aynı kalmalı, hız değişmelidir. Hız yön bilgisi içerdiği için yön değişince hız da değişir. Atlet geri döndüğünde sürati yine 5 m/s'dir ama hareket yönü tersine dönmüştür; hızı değişmiştir. Öteki sahnelerde ya sürat değişir ya da ikisi de aynı kalır."),
q("gerekli_bilgi","KG9","uzun şıklı","zor","Pembe montlu Dilara ile mavi montlu Rüzgâr, deniz fenerinin girişinden aynı anda yukarı çıkmaya başlıyor. Rüzgâr lamba odasına Dilara'dan önce ulaşıyor. Aldıkları yolların uzunluğu ölçülmemiştir.\n\n**Bu bilgilerle hangisi kesin olarak söylenebilir?**",
 ["Rüzgâr'ın hızının büyüklüğü daha fazladır; aynı yer değiştirmeyi daha kısa sürede yapmıştır.",("Dilara'nın sürati daha fazladır; merdivende daha uzun bir yol almıştır.","Uzun yolu yüksek sürat sanır; Dilara'nın süresi de uzundur, kesin karşılaştırma yapılamaz."),("Rüzgâr'ın yer değiştirmesi daha fazladır; lamba odasına daha önce ulaşmıştır.","Önce varmayı çok yer değiştirme sanır; ikisinin de ilk ve son konumu aynıdır."),("İkisinin hızlarının büyüklüğü eşittir; aynı yerden başlayıp aynı yerde durmuşlardır.","Yer değiştirme eşitliğini hız eşitliği sanır; süreler farklıdır.")],
 "İkisi de girişten lamba odasına çıkmıştır, yer değiştirmeleri eşittir. Rüzgâr bunu daha kısa sürede yaptığı için birim zamandaki yer değiştirmesi, yani hızının büyüklüğü daha fazladır. Dilara dönen merdivende daha uzun yol almış ama daha uzun süre de harcamıştır; ölçüm olmadan süratleri kesin karşılaştırılamaz.","P34","Asansörün düz, merdivenin dolanarak çıktığı yalnız görselde görülür."),
q("veri_yorumlama","KG2","görselli","orta","Bir gemi kaptanı, dört dakika boyunca süratgöstergesini ve pusulayı kaydediyor. Kayıtlardan geminin süratinin ve hızının ne zaman değiştiğini bulmaya çalışıyor.\n\n**Hangi geçişte geminin sürati aynı kalmış, hızı değişmiştir?**",
 ["1. dakikadan 2. dakikaya",("2. dakikadan 3. dakikaya","Yönün aynı kaldığı, süratin 20'den 35 km/h'ye çıktığı geçişi seçer."),("3. dakikadan 4. dakikaya","Süratin aynı kalmasına bakar; yön de değişmediği için hız aynı kalmıştır."),("Hiçbir geçişte","Sürat değişmeden hızın değişemeyeceğini sanır, pusulayı önemsemez.")],
 "1. dakikadan 2. dakikaya geçerken gösterge 20 km/h'de kalmış, pusula kuzeyden doğuya dönmüştür: sürat aynı, hız farklıdır. 2'den 3'e sürat de hız da değişir. 3'ten 4'e gösterge de pusula da aynıdır; ikisi de değişmez.","P35","Gösterge ve pusula değerleri yalnız tabloda verilir."),
q("tanim","KG12","bağlam","kolay","Sağlıklı yaşam günü için Tülin Hanım'a bir adımsayar veriliyor. Tülin Hanım evden çıkıp parkı dolaşıyor, markete uğruyor ve yeniden evine dönüyor. Adımsayar, gün sonunda \"3 km\" gösteriyor.\n\n**Adımsayarın gösterdiği değer hangi büyüklüktür?**",
 ["Alınan yol",("Yer değiştirme","Yürünen her uzunluğu yer değiştirme sanır; eve döndüğü için yer değiştirme sıfırdır."),("Sürat","Hareketle ilgili her değeri sürat sayar; kilometre, birim zamandaki yolu göstermez."),("Hız","Süre ve yön bilgisi aramaz; 3 km yalnız bir uzunluktur.")],
 "Adımsayar atılan bütün adımları sayar ve toplam uzunluğu verir; bu, alınan yoldur. Tülin Hanım evine döndüğü için ilk ve son konumu aynıdır, yer değiştirmesi sıfırdır. Sürat ve hız için süre de gerekirdi."),
q("oncullu","KG1","öncüllü","zor","Buz pistinde Ilgın ile Sinan, kırmızı noktadan zıt taraflara doğru aynı anda kaymaya başlıyor. Bir dakika sonra sarı noktada karşılaşıyorlar. İkisi de pistin kenarını izlemiştir.\n\n**Bu bir dakikalık harekette iki patencinin**\n\nI. aldıkları yollar eşittir.\nII. yer değiştirmeleri eşittir.\nIII. her andaki hızları eşittir.\n\n**ifadelerinden hangileri doğrudur?**",
 ["I ve II",("Yalnız I","Farklı taraflardan gittikleri için yer değiştirmelerinin zıt olduğunu sanır; başlangıç ve bitişleri aynıdır."),("Yalnız II","Pistin iki yarısının uzunluğunun eşit olduğunu fark etmez."),("I, II ve III","Baştaki ve sondaki konumların aynı olmasını yol boyunca yön eşitliği sanır.")],
 "İkisi de çemberin yarısını dolaşmıştır; alınan yollar eşittir, I doğrudur. İkisi de kırmızı noktadan sarı noktaya gelmiştir; yer değiştirmeleri aynıdır, II doğrudur. Yol boyunca biri üst, öteki alt yarıdan gittiği için hareket yönleri farklıdır; her andaki hızları eşit değildir, III yanlıştır.","P37","Patencilerin izlediği yarım çemberler yalnız görselde görülür.",sira=True),
q("gerekli_bilgi","KG9","görselli","zor","Bir spor uygulaması, dört sporcunun antrenman kayıtlarının bir bölümünü kaybetmiştir. Antrenör, hem süratini hem hızını bulabileceği sporcuyu arıyor.\n\n**Antrenörün aradığı sporcu hangisidir?**",
 ["M",("K","Alınan yol ve süre ile yetinir; hız için yer değiştirme de gerekir."),("L","Yol ve yer değiştirmenin bulunmasını yeterli sayar; süre olmadan ikisi de bulunamaz."),("N","Yer değiştirme ve süre ile yetinir; sürat için alınan yol da gerekir.")],
 "Sürat için alınan yol ile süre, hız için yer değiştirme (yönüyle) ile süre bilinmelidir. K'de yer değiştirme, L'de süre, N'de alınan yol kaydedilmemiştir. Üç bilginin de bulunduğu tek satır M'dir: 300 m, 120 m kuzey ve 150 s.","P38","Hangi bilgilerin eksik olduğu yalnız tabloda görülür."),
q("olumsuz_kok","KG3","bağlam","orta","Fen dersinde öğrenciler \"Yer değiştirmesi sıfır olan hareketler\" başlığıyla bir liste hazırlıyor. Her örnekte hareketin başı ve sonu belirtilmiştir.\n\n**Listeye <u>yazılmaması</u> gereken hareket hangisidir?**",
 ["Yolcularını bir kıyıdan alıp karşı kıyıya bırakan vapurun hareketi",("Atlıkarıncada üç tam tur atıp duran tahta atın hareketi","Çok dönmenin yer değiştirme oluşturduğunu sanır; at başladığı yerde durmuştur."),("Zemin kattan beşinci kata çıkıp zemin kata dönen asansörün hareketi","Asansörün yukarı çıkmasını yeterli sayar; ilk ve son konum zemin kattır."),("Yuvadan çıkıp yem toplayan ve aynı yuvaya dönen karıncanın hareketi","Alınan yolun uzunluğuna bakar; karınca başladığı yere dönmüştür.")],
 "Yer değiştirmenin sıfır olması için hareket başladığı yerde bitmelidir. Tahta at, asansör ve karınca başladıkları yere dönmüştür. Vapur ise bir kıyıdan karşı kıyıya geçmiş, ilk ve son konumu farklı olmuştur; listeye yazılmamalıdır."),
q("gorsel_yorumlama","KG17","görselli","kolay","Mavi tişörtlü Bartu ile kırmızı tişörtlü Alperen, yarım saat koşuyor. İkisinin de koşu süresi ve temposu aynıdır.\n\n**Yarım saat sonunda hangi çocuğun konumu değişmiştir ve neden?**",
 ["Yalnız Alperen'in; parkta ilerlemiş, bankları geride bırakmıştır.",("Yalnız Bartu'nun; koşu bandı ayaklarının altında hareket etmiştir.","Bandın hareketini çocuğun yer değiştirmesi sanır; Bartu aynı yerde kalmıştır."),("İkisinin de; koşan herkesin yer değiştirmesi olur.","Bacakların hareketini konum değişimi sayar, Bartu'nun saksının yanında kaldığını görmez."),("İkisinin de değil; ikisi de aynı tempoyla koşmuştur.","Aynı tempoyu konumun değişmemesi sanır; Alperen yolda ilerlemiştir.")],
 "Bartu koşu bandındadır; saksının yanından ayrılmaz, salondaki konumu değişmez. Alperen park yolunda ilerlemiş, bankları geçmiştir. Yer değiştirme, konumun değişmesidir; bu yüzden yalnız Alperen yer değiştirmiştir.","P40","Çocukların nerede koştuğu yalnız görselden anlaşılır."),
q("veri_yorumlama","KG15","görselli","orta","Limandaki yük aracı, depodan aldığı kasayı iskeleye taşıyor. Aracın izlediği yol kareli planda gösterilmiştir. Planda K kuzeyi, D doğuyu gösterir.\n\n**Aracın aldığı yol ve yer değiştirmesi hangisidir?**",
 ["120 m; 20 m, kuzeye",("20 m; 120 m, kuzeye","İki kavramı yer değiştirir; alınan yol, yer değiştirmeden küçük olamaz."),("120 m; 120 m, kuzeye","Yer değiştirmeyi izlenen yolun uzunluğu sanır, bitiş noktasını başlangıçla karşılaştırmaz."),("120 m; 20 m, batıya","Büyüklüğü bulur ama yönü aracın son hareketine göre yazar.")],
 "Araç 5 kare doğuya, 2 kare kuzeye, 5 kare batıya gitmiştir: 12 kare, yani 120 m yol almıştır. İskele deponun 2 kare kuzeyindedir; yer değiştirme 20 m ve kuzeye doğrudur. Aracın sonunda batıya gitmesi yer değiştirmenin yönünü belirlemez.","P41","Yolun kareleri ve ölçek yalnız planda bulunur."),
q("karsilastirma","KG1","görselli","zor","Robot yarışmasında K ve L robotları aynı anda harekete başlıyor ve 20 saniye sonra aynı anda duruyor. Hakem, robotların yollarını kareli zeminde inceliyor.\n\n**Hakem, robotların 20 saniyelik hareketi için ne yazmalıdır?**",
 ["Süratleri eşit, hızlarının büyüklüğü eşit, yönü farklıdır.",("Süratleri farklı, hızlarının büyüklüğü eşit, yönü farklıdır.","Yolların biçimi farklı olunca uzunluklarının da farklı olduğunu sanır; ikisi de 5 karedir."),("Süratleri eşit, hızlarının büyüklüğü farklı, yönü farklıdır.","Bitiş yerlerinin farklı olmasını uzaklık farkı sanır; 2 ve 1 karelik kaymalar yer değiştirmiştir."),("Süratleri eşit, hızlarının büyüklüğü eşit, yönü aynıdır.","Büyüklükleri doğru bulur ama K'nin daha çok sağa, L'nin daha çok yukarı bittiğini görmez.")],
 "K 3 + 1 + 1 = 5 kare, L 3 + 1 + 1 = 5 kare yol almıştır; süreler eşit olduğundan süratler eşittir. K başlangıcının 2 kare sağında ve 1 kare yukarısında, L 1 kare sağında ve 2 kare yukarısında durmuştur. Başlangıca uzaklıkları eşit ama yönleri farklıdır; hızların büyüklüğü eşit, yönü farklı olur.","P42","Robotların yolları ve bitiş yerleri yalnız çizimde görülür."),
q("tanim","KG18","bağlam","kolay","Hayvanat bahçesindeki bilgi levhasında \"Kanguru 15 m/s süratle koşabilir.\" yazıyor. Küçük Defne, ağabeyine bu yazının ne anlama geldiğini soruyor.\n\n**Ağabeyi hangi açıklamayı yapmalıdır?**",
 ["Kanguru koşarken her saniyede 15 metre yol alabilir.",("Kanguru koşarken 15 saniyede 1 metre yol alabilir.","Yol ile sürenin yerini değiştirir; m/s, bir saniyedeki metreyi bildirir."),("Kanguru en fazla 15 metre uzağa kadar koşabilir.","Sürati alınabilecek toplam yol sanır; birimdeki saniyeyi okumaz."),("Kanguru hep aynı yöne doğru 15 saniye koşabilir.","Sayıyı süre sayar; sürat, yön bilgisi de içermez.")],
 "Sürat, birim zamanda alınan yoldur. m/s biriminde birim zaman 1 saniye, yol ise metre ile ölçülür. 15 m/s, kangurunun her saniyede 15 metre yol alabildiğini anlatır; toplam yolu, süreyi ya da yönü bildirmez."),
q("neden_sonuc","KG17","görselli","orta","Bahçedeki bir tırtıl, toprağa dikili çubuğa tırmanıyor. Tepeye ulaştıktan sonra başı aşağıda geri iniyor. Kırmızı kurdele çubuğun tam ortasına bağlıdır.\n\n**1. durumdan 3. duruma kadar tırtılın aldığı yol ile yer değiştirmesi için hangisi doğrudur?**",
 ["Yol daha büyüktür; tırtıl tepeye çıkıp geri dönmüştür.",("İkisi eşittir; tırtıl düz bir çubukta hareket etmiştir.","Düz çizgiyi eşitlik için yeterli sayar; hareketin yönü değişmiştir."),("Yer değiştirme sıfırdır; tırtıl aşağıya inmiştir.","İnmeyi başa dönmek sanır; tırtıl çubuğun ortasındadır."),("Yer değiştirme daha büyüktür; tırtıl yukarıda kalmıştır.","Yer değiştirmenin yoldan büyük olabileceğini sanır.")],
 "Tırtıl önce çubuğun boyu kadar yukarı çıkmış, sonra boyun yarısı kadar inmiştir; aldığı yol bir buçuk çubuk boyudur. 3. durumda çubuğun ortasındadır; yer değiştirmesi yarım çubuk boyu ve yukarı doğrudur. Yön değiştirdiği için yol daha büyüktür.","P44","Tırtılın üç durumdaki yeri yalnız görselde görülür."),
q("karsilastirma","KG15","görselli","zor","Parktaki dört nokta, düz bir çizgi üzerinde eşit aralıklarla sıralanmıştır. Naz, Eren ve Işık kapıdan aynı anda çıkıyor ve hareketleri 5 dakika sonra aynı anda bitiyor.\n\n**Bu 5 dakikalık harekette hangi eşitlikler vardır?**",
 ["Naz ile Işık'ın süratleri, Naz ile Eren'in hızları eşittir.",("Naz ile Eren'in süratleri, Naz ile Işık'ın hızları eşittir.","Kavramları yer değiştirir; aynı yerde bitirmek hız, aynı yolu almak sürat eşitliği verir."),("Üçünün süratleri eşit, Eren ile Işık'ın hızları eşittir.","Süreler eşit olunca süratlerin de eşit olduğunu sanır; Eren daha kısa yol almıştır."),("Naz ile Işık'ın süratleri, Eren ile Işık'ın hızları eşittir.","Sürati doğru bulur; hızda yalnız yöne bakar, yer değiştirmelerin farklı olduğunu görmez.")],
 "İki komşu nokta arasına 1 aralık diyelim. Naz banka gidip çeşmeye döner: yol 3, yer değiştirme 1 aralık. Eren çeşmeye gider: ikisi de 1 aralık. Işık salıncağa gider: ikisi de 3 aralık. Süreler eşit olduğundan yolu eşit olan Naz ile Işık'ın süratleri, yer değiştirmesi aynı olan Naz ile Eren'in hızları eşittir.","P45","Kimin nereye gidip döndüğü yalnız çizimde görülür."),
q("genelleme","KG18","uzun şıklı","zor","Nurgül, \"Bir aracın sürati ile hızının büyüklüğü bazen eşit olabilir.\" cümlesini savunuyor. Arkadaşları bu cümleyi destekleyen bir kanıt istiyor.\n\n**Nurgül hangi gözlemi kanıt olarak göstermelidir?**",
 ["Düz rayda hiç dönmeden giden trenin aldığı yol, yer değiştirmesine eşit çıkmıştır.",("Dönel kavşakta bir tam tur atan otobüsün yer değiştirmesi sıfır çıkmıştır.","Yer değiştirme sıfırken alınan yol sıfır değildir; bu gözlem eşitliği değil farkı gösterir."),("Virajlı dağ yolunda giden kamyonun aldığı yol, yer değiştirmesinden uzun çıkmıştır.","Yol ile yer değiştirme farklıdır; aynı sürede sürat, hızın büyüklüğünden fazla olur."),("Düz caddede gidip geri dönen taksinin süratgöstergesi hep aynı değeri göstermiştir.","Göstergenin sabit kalmasını kanıt sayar; taksi geri döndüğü için yol ile yer değiştirme farklıdır.")],
 "Sürat birim zamandaki yol, hızın büyüklüğü birim zamandaki yer değiştirmedir. Aynı sürede ikisinin eşit olması için alınan yol ile yer değiştirme eşit olmalıdır. Bu, düz çizgide ve hep aynı yönde giden cisimlerde görülür; düz raydaki tren böyledir."),
q("hata_bulma","KG4","görselli","orta","Çınar, proje panosu için sürat ile hızı karşılaştıran bir tablo hazırlıyor. Tablodaki satırlardan birinde yanlış bilgi vardır.\n\n**Yanlış satır ve doğrusu hangi seçenekte verilmiştir?**",
 ["3. satır; süratin karşısına \"Evet\" yazılmalıdır.",("1. satır; süratin karşısına \"Evet\" yazılmalıdır.","Süratin yön bilgisi içerdiğini sanır; bu bilgi yalnız hız için gerekir."),("2. satır; hızın karşısına \"Hayır\" yazılmalıdır.","m/s'nin yalnız sürat birimi olduğunu sanır; iki kavram da bu birimle yazılır."),("4. satır; hızın karşısına \"Evet\" yazılmalıdır.","Hızın da alınan yola göre bulunduğunu düşünür; hız yer değiştirmeyle ilgilidir.")],
 "Sürat birim zamandaki alınan yoldur; bulmak için süre bilinmelidir. Çınar 3. satırda sürat için 'Hayır' yazmıştır, doğrusu 'Evet'tir. Yön yalnız hızda gerekir, m/s ikisinin de birimidir, alınan yol yalnız süratle ilgilidir; öteki satırlar doğrudur.","P47","Satırlara yazılan bilgiler yalnız tabloda bulunur."),
q("siniflama","KG2","görselli","kolay","Can Deniz, oyuncak trenini üç farklı ray düzeninde çalıştırıyor. Trenin sürati bütün raylarda aynı ve sabittir.\n\n**Trenin hızı hangi rayda, yol boyunca hiç değişmez?**",
 ["Yalnız 2'de",("Yalnız 1'de","Trenin sürekli dönmesini değişmezlik sanır; çemberde hareket yönü sürekli değişir."),("2 ve 3'te","U biçimli rayın düz bölümlerine bakar; dönüşte trenin yönü değişir."),("1, 2 ve 3'te","Süratin sabit olmasını hızın da sabit olması sanır.")],
 "Sürat sabit olsa da yön değişirse hız değişir. 1'de tren çember üzerinde döndüğü için, 3'te U dönüşünde yönü değiştiği için hızı değişir. 2'de ray düzdür; tren hep aynı yöne aynı süratle gider ve hızı değişmez.","P48","Rayların biçimi yalnız görselde görülür."),
q("gorus_degerlendirme","KG14","bağlam","kolay","Spor sayfası hazırlayan öğrenciler, haberlerde \"hız\" ve \"sürat\" sözcüklerini bilimsel anlamına uygun kullanmak istiyor. Editör dört cümleden yalnız birini onaylıyor.\n\n**Editörün onayladığı cümle hangisidir?**",
 ["Bisikletçi, yarışı ortalama 40 km/h süratle tamamladı.",("Bisikletçi, 40 km/h süratle doğuya giderek yön bildirdi.","Yön bildirme işini sürate verir; yönle birlikte verilen değer hızdır."),("Bisikletçinin hızı 40 kilometreydi, bu yolu çok sevdi.","Uzunluk birimini hız için kullanır; hızın biriminde zaman da bulunur."),("Bisikletçinin hızı 40 km/h idi, yönünü ise kimse bilmiyordu.","Yönü bilinmeyen bir değere hız der; yalnız büyüklük verilince sürat denir.")],
 "40 km/h değeri yön olmadan verildiğinde sürattir; 'ortalama 40 km/h süratle tamamladı' cümlesi doğrudur. Yön bildiren büyüklük sürat değil hızdır. Kilometre yalnız uzunluk birimidir. Yönü bilinmeyen harekette hız tam olarak söylenemez."),
q("dy_dizisi","KG5","görselli","zor","Tırmanma duvarında Elvan önce yukarı çıkıyor, sonra bir miktar inip dinlenme basamağında duruyor. Çıkış ve iniş aynı düz ip boyunca yapılmış, çizimde karışmaması için yan yana gösterilmiştir.\n\n1. Elvan'ın aldığı yol 3 m'dir.\n2. Elvan'ın yer değiştirmesi 3 m ve yukarı doğrudur.\n3. Elvan başlangıç noktasına kadar inerse yer değiştirmesi sıfır olur.\n\n**Cümlelerin doğru (D) ya da yanlış (Y) sırası hangisidir?**",
 ["Y, D, D",("D, D, D","Alınan yolu başlangıç ile son yer arasındaki uzaklık sanır; yol 5 + 2 = 7 m'dir."),("Y, Y, D","Yer değiştirmeyi çıkılan en büyük yükseklik olan 5 m sanır."),("Y, D, Y","Çok yol alındığı için yer değiştirmenin sıfır olamayacağını düşünür.")],
 "Elvan 5 m çıkmış, 2 m inmiştir; aldığı yol 7 m'dir, 1. cümle yanlıştır. Son yeri başlangıcın 5 − 2 = 3 m yukarısındadır, 2. cümle doğrudur. Başlangıca inerse ilk ve son konumu aynı olur; yer değiştirme sıfırlanır, 3. cümle doğrudur.","P50","Çıkış ve iniş uzunlukları yalnız çizimden sayılır."),
]

O=[
oy("karsilastir_acikla","kolay","Meltem ile köpeği Fındık, kulübenin önünden aynı anda yola çıkıyor ve topun yanına aynı anda varıyor. Yerde ikisinin de izleri kalmıştır.",
 [("**Meltem ile Fındık'ın aldıkları yolları ve yer değiştirmelerini karşılaştırınız.**","Fındık'ın aldığı yol daha uzundur; ağaçların çevresinden dolaşmıştır. Yer değiştirmeleri eşittir; ikisi de kulübeden topa gelmiştir.",3,"Yalnız yolları ya da yalnız yer değiştirmeleri doğru karşılaştıran cevap 1 puan; ikisini doğru yazıp hiçbirine gerekçe göstermeyen cevap 2 puan."),
  ("**Hangisinin süratinin daha büyük olduğunu gerekçesiyle yazınız.**","Fındık'ın; aynı sürede daha uzun yol almıştır.",2,"Fındık'ı yazıp sürenin eşit olduğundan söz etmeyen cevap 1 puan.")],"P51"),
oy("tablodan_cikarim","orta","Bir kurye şirketi, aynı anda yola çıkan üç aracın 20 dakikalık hareketini tabloya kaydediyor.",
 [("**Süratleri eşit olan iki aracı ve hızları eşit olan iki aracı tablodan belirleyiniz.**","Süratleri eşit: motosiklet ve bisiklet (aynı sürede 7 km). Hızları eşit: taksi ve motosiklet (aynı sürede 6 km, doğu).",4,"Doğru yazılan her ikili 2 puan; ikilinin yalnız bir aracını doğru yazan cevap o ikili için puan almaz."),
  ("**Motosiklet ile bisikletin hızlarının neden eşit olmadığını iki veri göstererek açıklayınız.**","Yer değiştirmelerinin büyüklüğü (6 km ve 5 km) ve yönü (doğu ve batı) farklıdır.",2,"Yalnız büyüklük farkını ya da yalnız yön farkını yazan cevap 1 puan.")],"P52"),
oy("ciz_hesapla","orta","Cenk, evden çıkıp mavi oklarla gösterilen yoldan markete gidiyor. Kroki kareli kâğıda ölçekli çizilmiştir.",
 [("**Cenk'in aldığı yolu ölçeği kullanarak bulunuz.**","3 + 4 + 3 = 10 kare; 10 × 100 = 1000 m.",2,"10 kareyi bulup metreye çevirmeyen cevap 1 puan."),
  ("**Cenk'in yer değiştirmesini kroki üzerinde bir okla göstererek büyüklüğünü ve yönünü yazınız.**","Evden markete düz bir ok çizilir: 4 kare, 400 m, doğuya.",3,"Doğru ok 1, büyüklük 1, yön 1 puan; oku marketten eve çizen cevap ok ve yön puanını alamaz.")],"P53"),
oy("iddia_sina","orta","Trafik haftasında iki öğrenci, yol kenarındaki \"50 km/h\" yazılı levhayı konuşuyor.\nGörkem: \"Bu levha araçların hızını sınırlar, çünkü sayı ve birim yazıyor.\"\nPerihan: \"Levha süratle ilgilidir, çünkü hangi yöne gidileceğini söylemiyor.\"",
 [("**Hangi görüşün bilimsel olarak doğru olduğunu gerekçesiyle belirleyiniz.**","Perihan'ınki doğrudur. Levhada yalnız büyüklük vardır, yön yoktur; bu değer sürattir.",3,"Yalnız 'Perihan' yazan cevap 1 puan; süratin yön bildirmediğini söyleyip levhayla ilişki kurmayan cevap 2 puan."),
  ("**Levhadaki bilgiyi bir araca ait hız bilgisine dönüştüren bir cümle yazınız.**","Örnek: 'Araç, kuzeye doğru 50 km/h ile gidiyor.' Yön ve değer içeren her cümle kabul edilir.",2,"Yön içeren ama değeri ya da birimi yazmayan cümle 1 puan.")]),
oy("hatayi_duzelt","orta","Bora, sınıf gezisinden sonra günlüğüne dört cümle yazıyor. Fen öğretmeni, cümlelerden ikisinin bilimsel olarak yanlış olduğunu söylüyor.",
 [("**Yanlış olan iki cümleyi nedenleriyle belirleyiniz.**","1. cümle: gösterge sürati bildirir, yön yoktur. 4. cümle: kaleye döndükleri için yer değiştirmeleri sıfırdır.",4,"Her doğru cümle 1, her doğru neden 1 puan; doğru olan 3. cümleyi yanlış sayan cevap, yazdığı doğru cümlelerden puan almaya devam eder."),
  ("**Bu iki cümleyi doğru biçimde yeniden yazınız.**","'Otobüsün göstergesi 70 km/h yazıyordu, süratimiz buydu.' ve 'Yer değiştirmemiz sıfırdı.'",2,"Doğru yazılan her cümle 1 puan.")],"P55"),
oy("deney_tasarla","zor","Bir grup öğrenci, kurmalı oyuncak arabanın hareketini inceleyip süratini ve hızını belirlemek için gereken verileri toplayacaktır. Masada kullanabilecekleri araçlar vardır.",
 [("**Toplanacak verileri ve her veri için kullanılacak aracı yazınız.**","Alınan yol ve yer değiştirme: şerit metre. Süre: kronometre. Hareketin yönü: pusula.",4,"Alınan yol, yer değiştirme, süre ve yönün her biri doğru araçla 1 puan; aracı yazılmayan veriye puan verilmez."),
  ("**Arabanın başladığı ve durduğu yeri nasıl belirleyeceğinizi açıklayınız.**","Başlangıç ve bitiş yeri bantla ya da tebeşirle işaretlenir; arabanın hep aynı noktası (örneğin ön ucu) kullanılır.",2,"İşaretlemeyi yazıp arabanın hangi noktasının kullanılacağını belirtmeyen cevap 1 puan.")],"P56"),
oy("genelle_uygula","orta","Ansiklopedide şu bilgiler yer alıyor: \"Kırlangıç, göç sırasında güneye doğru 40 km/h ile uçar. Çita, kısa mesafede 100 km/h ile koşar. Akıntı, şişeyi batıya doğru 2 m/s ile sürükler.\"",
 [("**Verilen üç bilgiyi sürat ve hız olarak ayırınız.**","Hız: kırlangıç (güneye) ve şişe (batıya). Sürat: çita (yön yok).",3,"Doğru gruba yazılan her bilgi 1 puan."),
  ("**Ayırırken kullandığınız kuralı bir cümleyle yazınız.**","Yalnız büyüklük verilmişse sürat, büyüklükle birlikte yön de verilmişse hızdır.",2,"Yalnız hızın ya da yalnız süratin kuralını yazan cevap 1 puan.")]),
oy("veri_yorumla","zor","Atletizm antrenörü, bir koşucunun üç turluk antrenmanını kaydediyor. Pistin bir tam turu her defasında aynı uzunluktadır.",
 [("**1. ve 2. turdaki süratleri nedeniyle karşılaştırınız.**","1. turdaki sürat daha büyüktür; aynı yol daha kısa sürede (2 dakika) alınmıştır.",2,"1. turu yazıp yolların eşit olduğunu belirtmeyen cevap 1 puan."),
  ("**Hızın hangi turda sıfırdan farklı olduğunu yer değiştirmeyi kullanarak açıklayınız.**","3. turda; koşucu karşı kenarda bitirmiştir, yer değiştirmesi sıfır değildir. 1 ve 2. turda başlangıca döndüğü için yer değiştirme ve ortalama hız sıfırdır.",3,"3. turu yazıp gerekçe vermeyen cevap 1 puan; yalnız 1 ve 2. turun sıfır olma nedenini açıklayan cevap 2 puan.")],"P58"),
oy("gorselden_acikla","orta","Kargo aracı, dönel kavşakta hiç yavaşlamadan ilerliyor. Aracın kavşaktaki iki anı yukarıdan görüntülenmiştir. Süratgöstergesinin değeri resimlerin altında yazılıdır.",
 [("**Aracın iki andaki süratini ve hızını karşılaştırınız.**","Süratleri eşittir (30 km/h). Hızları farklıdır; 1. anda sağa, 2. anda sola gitmektedir.",3,"Yalnız süratin eşit olduğunu yazan cevap 1 puan; hızların farklı olduğunu yön belirtmeden yazan cevap 2 puan."),
  ("**Aracın 1. andan başlayıp bir tam tur atması durumunda yer değiştirmesini nedeniyle yazınız.**","Sıfırdır; araç başladığı yere dönmüştür.",2,"'Sıfır' yazıp nedenini belirtmeyen cevap 1 puan.")],"P59"),
oy("kosul_yaz","orta","Deniz feneri bekçisi, telsizle iki teknenin hızlarının eşit olduğunu bildiriyor. Kıyıdaki görevli bu sözden teknelerin aynı yerde olduğu sonucunu çıkarıyor.",
 [("**Görevlinin çıkardığı sonucun doğru olup olmadığını gerekçesiyle değerlendiriniz.**","Doğru değildir. Hız, teknelerin nerede olduğunu değil ne kadar çabuk ve hangi yöne gittiğini bildirir; tekneler birbirinden uzakta olabilir.",3,"Yalnız 'yanlış' yazan cevap 1 puan; konum bilgisinden söz edip hızın neyi bildirdiğini yazmayan cevap 2 puan."),
  ("**İki teknenin hızlarının eşit olması için gereken iki koşulu yazınız.**","Süratleri eşit olmalı ve aynı yöne gitmelidirler.",2,"Her doğru koşul 1 puan.")]),
oy("gorus_degerlendir","orta","Ceylin ile Batu, sürat ve hızın aynı olup olmadığını tartışıyor. İkisi de görüşünü bir karta yazmıştır.",
 [("**Ceylin'in cümlesindeki doğru ve yanlış bölümleri belirleyiniz.**","Doğru: ikisinin de birimi km/h olabilir. Yanlış: aynı şey olmaları; hız yön de bildirir ve yer değiştirmeyle ilgilidir.",4,"Doğru bölüm 2, yanlış bölüm 2 puan; yanlış bölümü gösterip nedenini yazmayan cevap bu bölümden 1 puan alır."),
  ("**Batu'nun görüşünü destekleyen günlük yaşamdan bir örnek yazınız.**","Örnek: Aynı 50 km/h ile zıt yönlere giden iki arabanın süratleri eşit, hızları farklıdır.",2,"Zıt yönlere giden cisimleri yazıp süratlerinin eşit olduğunu belirtmeyen örnek 1 puan.")],"P61"),
oy("siniflandir_uygula","orta","Irmak kıyısında gözlem yapan bir kulüp, aynı anda gördükleri üç hareketliyi kaydediyor. Süratleri resmin altında verilmiştir.",
 [("**Süratleri eşit olan ikiliyi ve hızlarının yönü aynı olan ikiliyi yazınız.**","Süratleri eşit: kayık ve bisikletli (3 m/s). Yönleri aynı: kayık ve leylek (sağa).",4,"Her doğru ikili 2 puan; ikililerin yerini değiştiren cevap 1 puan."),
  ("**Hızları eşit olan bir ikili bulunup bulunmadığını gerekçesiyle açıklayınız.**","Yoktur; hız eşitliği için hem sürat hem yön aynı olmalıdır. Kayık ile bisikletlinin yönleri, kayık ile leyleğin süratleri farklıdır.",3,"'Yoktur' yazıp gerekçe vermeyen cevap 1 puan; yalnız bir ikiliyi inceleyen cevap 2 puan.")],"P62"),
oy("cikarim_yap","zor","Batı iskelesinden doğu iskelesine geçecek iki yolcudan biri feribota, öteki körfezi dolaşan otobüse biniyor. İkisi aynı anda yola çıkıyor ve aynı anda varıyor.",
 [("**Feribot ile otobüsün süratlerini planı kullanarak karşılaştırınız.**","Otobüsün sürati daha büyüktür; aynı sürede daha uzun yol almıştır (otobüs 10 kare, feribot 6 kare).",3,"Otobüsü yazıp yolların uzunluğunu göstermeyen cevap 1 puan; yolları karşılaştırıp sürenin eşitliğini yazmayan cevap 2 puan."),
  ("**Otobüsün feribottan önce varması için hangi büyüklüğün nasıl değişmesi gerektiğini açıklayınız.**","Otobüsün sürati daha da artmalıdır; yol aynı kalırken yalnız sürat artarsa süre kısalır. Bu durumda hızının büyüklüğü de feribotunkinden fazla olur.",3,"'Daha hızlı gitmeli' yazıp yolun aynı kaldığını belirtmeyen cevap 2 puan; yer değiştirmenin değişmesini öneren cevap puan almaz.")],"P63"),
oy("cozum_tasarla","zor","İtfaiye aracı, okuldaki yangın tatbikatına en kısa sürede ulaşmak istiyor. Şehir planında itfaiye ile okul arasında üç yol görülüyor. Aracın sürati açık olan yollarda aynıdır.",
 [("**Sürücünün hangi yolu seçmesi gerektiğini öteki yolları eleyerek açıklayınız.**","Park boyunca giden orta uzunluktaki yolu seçmelidir. En kısa yol devrilen ağaç yüzünden kapalıdır; gölün çevresindeki yol daha uzundur ve aynı süratle daha geç varılır.",3,"Doğru yolu seçip öteki iki yoldan yalnız birini eleyen cevap 2 puan; kapalı yolu seçen cevap puan almaz."),
  ("**Telsizle merkeze, aracın hızını tam bildiren bir mesaj yazınız.**","Örnek: 'Aracımız 60 km/h ile kuzeydoğuya, okula doğru gidiyor.' Değer, birim ve yön içermelidir.",2,"Değer ve birimi yazıp yön belirtmeyen mesaj 1 puan.")],"P64"),
oy("etkinlik_tasarla","zor","Sınıf, sürat ile hızın benzerlik ve farklılıklarını okul bahçesinde canlandırarak öğretmek istiyor. Rol alacak iki öğrenci ve bahçeye çizilmiş düz bir çizgi vardır.",
 [("**Süratleri eşit, hızları farklı iki yürüyüşü gösteren bir canlandırma tasarlayınız.**","Örnek: İki öğrenci çizginin ortasından aynı anda zıt yönlere, saniyede bir adım atarak yürür; on saniye sonra ikisi de on adım uzakta durur.",4,"Zıt yönü yazıp süratlerin nasıl eşit tutulacağını belirtmeyen cevap 2 puan; eşit adımı yazıp yönü aynı bırakan cevap 1 puan."),
  ("**Canlandırmayı izleyenlere sürat ile hızın bir benzerliğini söyleyecek cümleyi yazınız.**","Örnek: 'İkisini de bulmak için geçen süreyi bilmek gerekir.' ya da 'İkisi de m/s ile yazılır.'",2,"Benzerlik yerine farklılık yazan cevap puan almaz; yalnız 'ikisi de hareketle ilgilidir' yazan cevap 1 puan.")]),
]
