KOD="FB.6.2.1"; AD="Bir cisme etki eden aynı doğrultudaki kuvvetler arasındaki ilişkileri açıklayarak bileşke kuvveti yapılandırabilme"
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
def _p09(ax):
    ax.set_xlim(-5.9,5.9); ax.set_ylim(-1.1,1.1); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0,0),.3,fc="none",ec="#333",lw=3)); _dinamo(ax,-.3,0,7,-1,ad="1. dinamometre (N)"); _dinamo(ax,.3,0,4,1,ad="2. dinamometre (N)")
def _p42(ax):
    ax.set_xlim(-5.9,6.1); ax.set_ylim(-1.8,1.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((-.3,-1.1),.6,2.2,fc="#e0c097",ec="#5d4037",lw=1.4)); _dinamo(ax,-.3,0,6,-1,ad="Soldaki dinamometre (N)")
    _dinamo(ax,.3,.8,0,1,gizli=True); _dinamo(ax,.3,-.8,0,1,gizli=True)
def _p17(ax):
    ax.set_xlim(-3.4,3.4); ax.set_ylim(-2.6,2.9); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(mp.Polygon([(-.8,.5),(.8,.5),(.6,-.8),(-.6,-.8)],fc="#90a4ae",ec="#37474f",lw=1.5,zorder=3)); ax.text(0,-.15,"Kova",ha="center",va="center",fontsize=10.5,weight="bold",zorder=5)
    _okk(ax,(-.45,.5),(-.45,2.3)); _okk(ax,(.45,.5),(.45,2.1)); _okk(ax,(0,-.8),(0,-2.4),RK[1])
    ax.text(-.65,1.7,"1. işçi\n45 N",ha="right",va="center",fontsize=10); ax.text(.65,1.6,"2. işçi\n40 N",ha="left",va="center",fontsize=10); ax.text(.25,-1.8,"Kovanın ağırlığı\n60 N",ha="left",va="center",fontsize=10)
def _p24(ax):
    x=[10,20,30,40]
    for y,s,e,c in (([300,320,310,280],"-o","Kırmızı robot (sağa iter)","#c62828"),([260,300,340,280],"--s","Mavi robot (sola iter)","#1565c0")): ax.plot(x,y,s,c=c,label=e,lw=2)
    ax.set_xticks(x); ax.set_yticks(range(240,361,20)); ax.set_ylim(240,375); ax.grid(alpha=.4); ax.set_xlabel("Zaman (s)",fontsize=10); ax.set_ylabel("Uygulanan kuvvet (N)",fontsize=10); ax.legend(fontsize=9.5,loc="upper center",ncol=2,frameon=False,bbox_to_anchor=(.5,1.16)); ax.spines[["top","right"]].set_visible(False)
def _p27(ax):
    ax.set_xlim(-.2,18.2); ax.set_ylim(-1.3,4.4); ax.set_aspect("equal"); ax.axis("off")
    for ox,ad,ol,A in ((0,"K teknesi","1 kare = 2 N",[(1,3,6,"#1565c0"),(4,1,-1,"#c62828")]),(10,"L teknesi","1 kare = 5 N",[(1,3,4,"#1565c0"),(4,1,-2,"#c62828")])):
        for i in range(9): ax.plot([ox+i]*2,[0,4],c="#b0bec5",lw=.8)
        for i in range(5): ax.plot([ox,ox+8],[i,i],c="#b0bec5",lw=.8)
        for x,y,u,c in A: _okk(ax,(ox+x,y),(ox+x+u,y),c,3.2)
        ax.text(ox+4,-.75,f"{ad} ({ol})",ha="center",va="center",fontsize=9.5,weight="bold")
def _p33(ax):
    ax.set_xlim(-6.8,8.8); ax.set_ylim(-1.2,3.6); ax.axis("off"); ax.plot([-6,8],[0,0],c="k",lw=1.6)
    for i in range(-6,9): ax.plot([i,i],[-.12,.12],c="k",lw=1.2); ax.text(i,-.55,str(abs(i)),ha="center",va="center",fontsize=9.5)
    for i,(a,b,c) in enumerate(((0,6,"#1565c0"),(6,-3,"#c62828"),(-3,2,"#1565c0"))):
        y=2.7-i*.95; _okk(ax,(a,y),(b,y),c); ax.text((a+b)/2,y+.33,f"{i+1}. adım",ha="center",va="center",fontsize=9.5)
    for a,y in ((6,2.7),(-3,1.75),(2,.8)): ax.plot([a,a],[0,y],":",c="#777",lw=1.2)
    ax.text(-6,-1.05,"◄ sola",fontsize=9.5,va="center"); ax.text(8,-1.05,"sağa ►",fontsize=9.5,va="center",ha="right")
CIZ={
 "P02":kareli([(1,3,5,RK[0],"Ayça"),(7,1,-2,RK[1],"Berk")],9,4,gen=(4.8,2.5)),
 "P04":tab(["Robot","Sağa çeken kollar","Sola çeken kollar"],[["K","14 N","6 N"],["L","5 N","13 N"],["M","3 N ve 5 N","çalışmıyor"],["N","8 N","8 N"]]),
 "P06":grup(["K","L","M","N"],[[50,70,45,60],[25,55,10,20]],["İleri çeken kuvvet","Geri çeken kuvvet"],"Kuvvet (N)"),
 "P08":defter("Kutuya etki eden kuvvetlerin bileşkesi",["Veri: Sağa 9 N ve 6 N, sola 4 N ve 3 N","1. adım: Sağa toplam 9 + 6 = 15 N","2. adım: Sola toplam 4 + 3 = 7 N","3. adım: Bileşke 15 + 7 = 22 N","4. adım: Büyük toplam sağa, bileşke sağa"],gen=(5,2.7)),
 "P09":(_p09,(6,1.5)),
 "P11":tab(["Kuvvetin özelliği","Ozan'ın yazdığı"],[["Uygulama noktası","Çekmecenin kulpu"],["Doğrultu","Kendine doğru (sola)"],["Yön","Yatay"],["Büyüklük","15 N"]]),
 "P14":yonlu(["1. deneme","2. deneme","3. deneme","4. deneme"],[5,-4,0,12],gen=(5.4,2.7)),
 "P15":tab(["Durum","1. kuvvet","2. kuvvet"],[["1","6 N, sağa","2 N, sağa"],["2","6 N, sağa","2 N, sola"],["3","3 N, sola","3 N, sola"],["4","1 N, sola","5 N, sola"]]),
 "P16":kareli([(1,5,4,RK[0],"1. kuvvet"),(9,3,-1,RK[1],"2. kuvvet"),(6,1,-2,RK[2],"Bileşke")],10,6,gen=(4.8,3.1)),
 "P17":(_p17,(4.2,3.3)),
 "P19":agac("Zıt yönlü iki kuvvetin bileşkesi, büyük kuvvetin yönündedir.","Kuvvetin yönü ile doğrultusu aynı anlama gelir.","Bileşke, birden çok kuvvetin yaptığı etkiyi tek başına yapar."),
 "P20":tab(["Motor","Kuvveti","Çekme yönü"],[["M1","20 N","sağa"],["M2","35 N","sağa"],["M3","25 N","sola"],["M4","5 N","sağa"]]),
 "P22":dizi([("K",[("45 N",45)],[("30 N",30)]),("L",[("30 N",30)],[("45 N",45)]),("M",[("30 N",30),("45 N",45)],[]),("N",[("30 N",38)],[("45 N",38)])],.043,gen=(6,2.7),hw=4.9),
 "P24":(_p24,(5.4,3.1)),
 "P27":(_p27,(6,2.1)),
 "P29":tab(["Deneme","1. kuvvet","2. kuvvetin büyüklüğü","Bileşkenin büyüklüğü"],[["1","8 N, sağa","5 N","3 N"],["2","8 N, sağa","5 N","13 N"],["3","8 N, sağa","12 N","4 N"]],sar=[9,12,14,14],w=[1.05,1.25,1.5,1.5]),
 "P31":dizi([("K",[("12 N",12),("7 N",7)],[("9 N",9)])],.24,ncol=1,gen=(4.8,1.6),hw=5,vh=2),
 "P33":(_p33,(5.8,2.4)),
 "P35":yonlu(["1. gün","2. gün","3. gün"],[4,-6,0],gen=(5.2,2.3)),
 "P38":dizi([("K",[("10 N",10)],[]),("L",[],[("10 N",10)])],.2,gen=(5.8,1.3),vh=1.8,hw=5.2),
 "P39":dizi([("Sandık",[("15 N",15)],[("6 N",6),("4 N",4)])],.2,ncol=1,gen=(4.8,1.6),hw=5,vh=2),
 "P40":tab(["Robot","1. motor (ileri)","2. motor (ileri)","Rüzgâr (geri)"],[["K","18 N","16 N","10 N"],["L","25 N","12 N","9 N"],["M","19 N","18 N","4 N"],["N","15 N","14 N","12 N"]]),
 "P42":(_p42,(6,1.9)),
 "P45":grup(["Naz","Efe","Su","Kaan"],[[25,40,20,15]],["k"],"Uygulanan kuvvet (N)",gen=(4.8,2.8)),
 "P46":tab(["Deneme","Girilen kuvvetler","Ekranda görünen"],[["1","7 N sağa, 3 N sağa","10 N sağa"],["2","7 N sağa, 3 N sola","4 N sağa"],["3","2 N sağa, 9 N sola","7 N sola"]]),
 "P49":kartlar([("K kartı","Büyük toplamdan küçük toplamı çıkar."),("L kartı","Kuvvetleri yönlerine göre iki gruba ayır."),("M kartı","Bileşkeye büyük toplamın yönünü yaz."),("N kartı","Her gruptaki kuvvetleri kendi içinde topla.")]),
 "P52":tab(["Araç","Doğuya çeken kuvvetler","Batıya çeken kuvvetler"],[["1. araç","30 N ve 45 N","60 N"],["2. araç","25 N","20 N ve 20 N"],["3. araç","50 N","15 N ve 20 N"]]),
 "P53":kareli([(1,5,6,RK[0],"1. kuvvet"),(10,3,-3,RK[1],"2. kuvvet"),(10,1,-1,RK[1],"3. kuvvet")],11,6,gen=(5,3.1),olcek="1 kare = 4 N"),
 "P55":defter("Kerim'in çözümü",["Kuvvetler: 24 N sağa, 10 N sola, 8 N sola","Sola toplam: 10 + 8 = 18 N","Bileşke: 24 + 18 = 42 N","Yön: iki kuvvet sola olduğu için sola"],gen=(5,2.3)),
 "P57":grup(["9.00","9.10","9.20","9.30"],[[120,150,140,90],[80,100,140,110]],["Kıyıya çeken ip","Açığa çeken akıntı"],"Kuvvet (N)",gen=(5.6,3)),
 "P59":dizi([("Araba",[("8 N",8)],[("5 N",5)])],.3,ncol=1,gen=(4.6,1.3),hw=4.6,vh=1.8),
 "P61":tab(["Deneme","Sağdaki dinamometre","Soldaki dinamometre","Halkadaki bileşke"],[["1","6 N","2 N","4 N, sağa"],["2","3 N","7 N","4 N, sola"],["3","9 N","ölçülmedi","4 N, sağa"]],sar=[9,14,14,14],w=[1.05,1.45,1.45,1.35]),
 "P64":kartlar([("1. kart","5 N, sağa"),("2. kart","9 N, sola"),("3. kart","3 N, sağa"),("4. kart","6 N, sağa"),("5. kart","2 N, sola"),("6. kart","4 N, sola")],ncol=3,gen=(5.4,2.1)),
}
GEM={
 "P01":("One wide panel, straight side view of a warehouse aisle with a flat grey floor. In the centre stands one large closed wooden crate. A male worker in a blue overall stands on the LEFT side of the crate and pushes it with both palms toward the right, body leaning right. A second male worker in an orange overall stands on the RIGHT side of the crate, facing right with his back toward the crate, pulling a taut horizontal rope that is tied to the crate's right face, so he also moves it toward the right. The rope is perfectly horizontal and tight. No motion lines, no arrows. Exactly two people and one crate.",["Arda: 120 N","Sandık","Selim: 80 N"]),
 "P03":("One wide panel, side view of a school playground tug-of-war on grass. One long horizontal taut rope with a small red ribbon tied at its exact middle. On the LEFT side of the ribbon exactly THREE children hold the rope and lean back to the left; on the RIGHT side of the ribbon exactly TWO children hold the rope and lean back to the right. All five children have similar size and are clearly separated so they can be counted easily. No arrows, no score, nobody else in the scene.",[]),
 "P07":("One wide panel, side view of a snowy field. In the middle a wooden sled carrying a tied bundle of firewood. Two husky dogs stand one behind the other to the RIGHT of the sled, both facing right and pulling it to the right with taut horizontal harness lines. To the LEFT of the sled a child in a red coat faces the sled, leans back to the left and holds a taut horizontal rope tied to the rear of the sled, slowing it down. Exactly one child, two dogs, one sled, evenly spaced from left to right: child, sled, first dog, second dog. No arrows.",["Çocuk: 40 N","Kızak","1. köpek: 70 N","2. köpek: 60 N"]),
 "P10":("Two panels side by side, close-up side view. In each panel an identical metal coil spring lies horizontally on a table, its left end fixed to an identical wooden wall block. In each panel the same hand pushes the free right end of the spring toward the left with a flat palm at exactly the same spot. Panel 1: the spring is compressed only slightly, the coils are still far apart. Panel 2: the spring is strongly compressed to about half its length, the coils are very close together. The hand posture, contact point and pushing direction are identical in both panels. No arrows.",["1","2"]),
 "P13":("Four separate panels in one row, each showing one hand action in side view. Panel 1: a hand lifts a full water bucket straight upward by its handle. Panel 2: a hand pulls a kitchen drawer straight out toward the left by its knob. Panel 3: two hands push an empty supermarket trolley toward the right along a flat floor. Panel 4: a hand presses straight down on the top of a desk stapler. The objects are large and clear. No arrows, no motion lines.",["1","2","3","4"]),
 "P18":("One wide panel, side view of a living room with a smooth floor. In the centre a long green sofa. To the LEFT of the sofa a man in a white shirt pushes the sofa toward the right with both hands. To the RIGHT of the sofa a woman in a yellow sweater faces right and pulls the sofa toward the right with a taut horizontal strap attached to the sofa. Also to the RIGHT of the sofa, closer to it, a teenager in a purple hoodie faces left and pushes the sofa's right armrest toward the left with both hands. Exactly three people, clearly separated, sofa in the middle. No arrows.",["Beyaz kazaklı","Kanepe","Mor kazaklı","Sarı kazaklı"]),
 "P21":("Four separate panels in a 2 by 2 grid, each showing exactly two children acting on one object, side view. Panel 1 (top left): both children stand behind a broken toy pedal car on its left side and push it to the right. Panel 2 (top right): two children hold the two opposite ends of one long pillow, one leaning to the left and the other leaning to the right, both pulling. Panel 3 (bottom left): one child in front pulls a small wagon to the right with a taut handle while the other child behind it pushes it to the right. Panel 4 (bottom right): two children side by side both pull the same sled to the right with two taut ropes. Mark panel 1 with a small star, panel 2 with a small triangle, panel 3 with a small circle, panel 4 with a small square in the corner. No arrows.",[]),
 "P26":("Three panels side by side, top view of a wooden board. In the middle of each panel lies an identical small blue wooden block. Identical red rubber bands, all stretched by exactly the same length, connect the block horizontally to nails on the board. Panel 1: ONE rubber band goes from the block to a nail on the left and ONE rubber band goes from the block to a nail on the right. Panel 2: ONE rubber band on the left side and TWO parallel rubber bands on the right side. Panel 3: NO rubber band on the left side and TWO parallel rubber bands on the right side. A finger from above holds the block still in each panel. No arrows.",["1","2","3"]),
 "P30":("One panel, side view cross-section of a glass swinging door seen from its edge, so the door appears as a thin vertical slab in the middle of the picture. A boy in a green T-shirt stands on the LEFT of the door and pushes it with both palms toward the right. A girl in a red dress stands on the RIGHT of the door and pushes it with both palms toward the left. Both palms are at the same height. The door is still vertical. No arrows, no other people.",["Mert: 25 N","Kapı","Derya: 40 N"]),
 "P34":("One panel, side view of a bedroom. Two children stand facing each other at opposite ends of one stretched striped blanket held horizontally at chest height; the left child leans back to the left and pulls the blanket to the left, the right child leans back to the right and pulls it to the right. Both children have the same height and similar effort, so it is not possible to tell who is stronger. The blanket is flat and tight. No arrows.",["Can","Battaniye","Efe"]),
 "P37":("One wide close-up panel, side view of flat ground. A single long green leaf lies horizontally in the middle. At the RIGHT end of the leaf exactly FIVE black ants grip the leaf and pull it to the right, bodies pointing right. At the LEFT end of the leaf exactly TWO black ants grip the leaf and pull it to the left, bodies pointing left. All ants are identical in size, large, well separated and easy to count. No other insects, no arrows.",[]),
 "P41":("Two panels side by side, side view of a flat sports field with green grass. Each panel shows an identical heavy cylindrical lawn roller with a horizontal push bar. Panel 1: exactly ONE worker in a blue uniform stands on the left and pushes the bar toward the right. Panel 2: exactly THREE workers in the same blue uniform stand next to each other on the left, all pushing the bar toward the right with the same posture. No arrows, no other people.",["1. durum","2. durum"]),
 "P44":("One wide panel, side view of a long table. In the middle a small toy cart with a tall white sail, standing still because a wooden pin blocks its wheel. On the LEFT side of the cart two identical table fans stand one behind the other, both facing right toward the sail, blades spinning (blurred), with light paper ribbons on their grilles streaming horizontally to the right. On the RIGHT side of the cart one larger table fan faces left toward the sail, but it is switched OFF: its blades are clearly still and its paper ribbon hangs straight down. Exactly three fans and one cart. No arrows.",["1. pervane: 12 N","2. pervane: 12 N","Araba","3. pervane: 15 N"]),
 "P48":("Three panels side by side, side view of an identical wooden toy train standing on a straight track: a red engine at the RIGHT end, then two yellow wagons to its left. Panel 1: a finger touches the back of the LAST wagon (left end) and pushes it toward the right. Panel 2: a hand holds a small hook at the FRONT of the engine (right end) and pulls it toward the right, the arm coming from the right side. Panel 3: a finger touches the FRONT of the engine (right end) and pushes it toward the left. The contact points are clearly visible. No arrows.",["1","2","3"]),
 "P50":("One wide panel, side view of a sandy beach. In the middle a small wooden rowing boat on the sand. At the RIGHT of the boat two fishermen, one with a RED cap and one with a BLUE cap, face right and pull the boat to the right with two separate taut ropes tied to the boat's right end. At the LEFT of the boat a third fisherman with a GREEN cap faces right and pushes the boat's left end toward the right with both hands. The sea is at the far right. Exactly three people. No arrows.",["Yeşil şapkalı","Kayık","Kırmızı ve mavi şapkalı"]),
 "P51":("One wide panel, side view of a theatre stage with red curtains. In the middle a tall painted cardboard-and-wood castle scenery piece on small wheels. On the LEFT of the scenery two stagehands in black T-shirts, one behind the other, push it toward the right. On the RIGHT of the scenery one stagehand in a grey T-shirt pushes it toward the left to keep it from rolling too fast. Order from left to right: first pusher, second pusher, scenery, the grey stagehand. Exactly three people. No arrows.",["1. görevli: 65 N","2. görevli: 55 N","Dekor","3. görevli: 30 N"]),
 "P56":("One panel, slightly elevated front view of a classroom desk with exactly these objects laid out separately: two identical spring dynamometers with hooks at both ends (blank scales without numbers), one small metal ring, three equal pieces of string, one sheet of plain squared paper, one red and one blue pencil, one ruler without numbers. Nothing else on the desk. No people, no arrows.",[]),
 "P58":("Two panels side by side, side view of an identical red telephone-booth-sized wardrobe standing on a smooth corridor floor. Panel 1: a tall man on the left side pushes the wardrobe to the right, while a boy on the right side pushes it to the left. Panel 2: the same tall man on the left side still pushes to the right in exactly the same posture, and the same boy is now also on the left side, behind the wardrobe next to the man, pushing it to the right. The wardrobe is identical in both panels. No arrows.",["1. durum","2. durum"]),
 "P60":("Three panels side by side showing the same strong man in a vertical action with one identical blue barrel. Panel 1: he pulls a vertical taut rope that lifts the barrel straight up from the ground through a hole in a platform. Panel 2: on flat ground he pushes the barrel toward the right with both hands. Panel 3: on flat ground he stands on the right side of the barrel and pulls it toward the right with a taut horizontal rope. Barrel size identical in all panels. No arrows.",["1: 200 N","2: 200 N","3: 150 N"]),
 "P63":("One wide panel, top view of a calm harbour. In the middle a large cargo ship pointing right. At the right (bow) side one small orange tugboat pulls the ship to the right with a taut straight cable. At the left (stern) side one small green tugboat touches the ship's stern with its padded nose and pushes it to the right. A third small yellow tugboat floats at the far left with its cable lying slack and curved on the water, not pulling. Exactly one ship and three tugboats. No arrows.",["Sarı römorkör","Yeşil römorkör","Gemi","Turuncu römorkör"]),
 "P65":("One wide panel, side view of a schoolyard after rain. A wheeled concrete basketball hoop base stands in the middle of the yard. On its LEFT side there is a solid brick wall very close to it, leaving only a narrow gap where nobody can stand. On its RIGHT side there is a wide empty area; a long rope hangs from a hook on the right side of the base and lies on the ground. Four students wait together at the right side, looking at the base. No arrows, nobody is touching the base.",[]),
}

T=[
q("gorsel_yorumlama","KG3","görselli","kolay","Arda ile Selim, depodaki ağır sandığı rafların arasından geçirmeye çalışıyor. İkisinin uyguladığı kuvvetler aynı doğrultudadır ve büyüklükleri adlarının yanında yazmaktadır.\n\n**Sandığa etki eden bileşke kuvvet aşağıdakilerden hangisidir?**",
 ["200 N, sağa",("40 N, sağa","Kişiler sandığın iki yanında durduğu için kuvvetleri zıt yönlü sayar ve 120 − 80 işlemini yapar."),("200 N, sola","Büyüklükleri doğru toplar ama Arda'nın durduğu tarafı kuvvetin yönü sanır."),("120 N, sağa","Yalnız büyük kuvveti alır, Selim'in çektiği ipi hesaba katmaz.")],
 "Arda sandığı soldan sağa doğru itmekte, Selim ise ipi sağa doğru çekmektedir. Biri itse, öteki çekse de iki kuvvet de sağa doğrudur. Aynı yönlü kuvvetler toplanır: 120 + 80 = 200 N. Bileşke kuvvet 200 N ve sağa doğrudur.","P01","Öğrenci kuvvetlerin yönünü kişilerin duruşundan alır."),
q("temsil_donusumu","KG7","görselli","kolay","Ayça ile Berk, aynı doğrultuda kuvvet uygulayarak oyuncak bir kamyonu çekiyor. Kuvvetlerini kareli kâğıda ölçekli oklarla çiziyorlar. Şimdi bileşke kuvvetin okunu aynı kâğıda ekleyecekler.\n\n**Bileşke kuvvetin oku nasıl çizilmelidir?**",
 ["3 kare uzunluğunda, sağa doğru",("7 kare uzunluğunda, sağa doğru","Okların zıt yönlü olduğuna bakmadan 5 ile 2'yi toplar."),("3 kare uzunluğunda, sola doğru","Farkı doğru bulur ama yönü küçük kuvvete göre seçer."),("5 kare uzunluğunda, sağa doğru","Büyük kuvvetin tek başına bileşkeyi belirlediğini düşünür, Berk'in kuvvetini çıkarmaz.")],
 "Ayça'nın oku sağa doğru 5 kare, Berk'in oku sola doğru 2 karedir. Kuvvetler zıt yönlü olduğundan büyükten küçük çıkarılır: 5 − 2 = 3 kare. Bileşke büyük kuvvetin yönünde, yani sağa doğru çizilir.","P02","Öğrenci kuvvetlerin büyüklük ve yönünü okların uzunluğundan alır."),
q("veri_yorumlama","KG15","görselli","orta","Okul şenliğindeki halat çekme oyununda her çocuk halata 90 N büyüklüğünde yatay kuvvet uyguluyor. Oyun başladığı anda takımların görünümü aşağıdaki gibidir.\n\n**Bu anda halata etki eden bileşke kuvvet nedir?**",
 ["90 N, sola",("450 N, sola","Beş çocuğun kuvvetini yönlerine bakmadan toplar: 5 × 90."),("90 N, sağa","Farkı doğru bulur ama yönü kişi sayısı az olan takıma verir."),("270 N, sola","Yalnız kalabalık takımın toplam kuvvetini yazar, karşı takımı unutur.")],
 "Solda 3 çocuk vardır, sola çeken toplam kuvvet 3 × 90 = 270 N olur. Sağda 2 çocuk vardır, sağa çeken toplam kuvvet 180 N olur. Zıt yönlü kuvvetler çıkarılır: 270 − 180 = 90 N. Bileşke büyük olan sola doğrudur.","P03","Öğrenci takımlardaki çocuk sayısını yalnız görselden sayar."),
q("karar","KG8","görselli","orta","Bir teknoloji atölyesinde dört robotun kolları, aynı doğrultudaki iplerle birer metal bloğu çekiyor. Teknisyen, bileşke kuvvetleri hem büyüklük hem yön bakımından eşit olan iki robotu yarışmaya göndermek istiyor.\n\n**Tablodaki değerlere göre teknisyen hangi iki robotu seçmelidir?**",
 ["K ve M",("K ve L","İkisinde de farkın 8 N olduğunu görür ama yönlerin zıt olduğunu gözden kaçırır."),("L ve N","L'nin bileşkesi olan 8 N ile N'nin tek kolundaki 8 N'u eşleştirir."),("M ve N","M'de sağa toplam 8 N, N'de sağa 8 N görünce N'nin sola çeken kolunu unutur.")],
 "K'nin bileşkesi 14 − 6 = 8 N sağa, L'ninki 13 − 5 = 8 N soladır. M'de iki kol da sağa çektiği için 3 + 5 = 8 N sağa bulunur. N'de 8 N sağa ve 8 N sola birbirini götürür. Hem büyüklüğü hem yönü eşit olanlar K ve M'dir.","P04","Kolların uyguladığı kuvvet ve yönler yalnız tabloda verilir."),
q("oncullu","KG13","öncüllü","orta","Bir robotun iki motoru, aynı doğrultuda 8 N ve 5 N büyüklüğünde kuvvet uygulayabiliyor. Yazılımcı, motorların yönlerini istediği gibi ayarlıyor ve robota etki eden bileşke kuvveti hesaplıyor.\n\n**Bileşke kuvvetin büyüklüğü**\n\nI. 3 N\nII. 13 N\nIII. 40 N\n\n**değerlerinden hangileri olabilir?**",
 ["I ve II",("Yalnız II","Bileşkeyi her zaman toplama ile bulur, zıt yönlü ayarı düşünmez."),("Yalnız I","Motorların yalnız zıt yönde çalışabileceğini sanır."),("II ve III","Aynı yönlü kuvvetlerin büyüklüklerini çarpmanın da bileşke vereceğini sanır.")],
 "Motorlar aynı yöne ayarlanırsa kuvvetler toplanır: 8 + 5 = 13 N, II olabilir. Zıt yönlere ayarlanırsa çıkarılır: 8 − 5 = 3 N, I de olabilir. 40 N iki sayının çarpımıdır; iki kuvvetin bileşkesi toplamlarından büyük olamaz, III olamaz.",sira=True),
q("grafik_yorumlama","KG1","grafikli","orta","Lunaparkta dört yük arabası, ileri ve geri yönde çeken iki halata bağlanıyor. Görevli, arabaların bileşke kuvvetlerini karşılaştırmak için kuvvet ölçümlerini grafiğe aktarıyor.\n\n**Arabalara etki eden bileşke kuvvetlerin küçükten büyüğe sıralanışı hangisidir?**",
 ["L < K < M < N",("M < K < N < L","Yalnız ileri çeken kuvvetleri sıralar: 45, 50, 60, 70."),("M < N < K < L","Yalnız geri çeken kuvvetleri sıralar: 10, 20, 25, 55."),("N < M < K < L","Farkları doğru bulur ama büyükten küçüğe doğru yazar.")],
 "İki halat zıt yönde çektiği için her arabada ileri kuvvetten geri kuvvet çıkarılır. K: 50 − 25 = 25 N, L: 70 − 55 = 15 N, M: 45 − 10 = 35 N, N: 60 − 20 = 40 N. En büyük ileri kuvvet L'dedir ama geri kuvveti de büyük olduğundan bileşkesi en küçüktür.","P06","Öğrenci her arabanın ileri ve geri kuvvetini grafikten okur."),
q("gorsel_yorumlama","KG3","görselli","kolay","Odun taşıyan bir kızağı iki köpek çekerken küçük Yağız kızağa bağlı ipi tutuyor. Üçünün uyguladığı kuvvetler aynı doğrultudadır.\n\n**Kızağa etki eden bileşke kuvvet hangisidir?**",
 ["90 N, sağa",("170 N, sağa","Üç kuvveti de aynı yönlü sayıp toplar: 70 + 60 + 40."),("130 N, sağa","Yalnız köpeklerin kuvvetini toplar, Yağız'ın çekişini hesaba katmaz."),("30 N, sola","Köpeklerin zıt yönde çektiğini sanıp 60 + 40 − 70 işlemini yapar.")],
 "Köpeklerin ikisi de sağa çeker: 70 + 60 = 130 N. Yağız arkada kalmış ve ipi sola çekmektedir: 40 N. Zıt yönlü toplamların farkı alınır: 130 − 40 = 90 N. Büyük toplam sağa olduğu için bileşke sağa doğrudur.","P07","Kuvvetlerin yönleri köpeklerin ve çocuğun duruşundan anlaşılır."),
q("hata_bulma","KG4","bağlam","orta","Poyraz, dört kuvvetin etkisindeki bir kutu için bileşke kuvveti bulmaya çalışıyor. Arkadaşı deftere bakınca sonucun yanlış olduğunu söylüyor.\n\n**Poyraz ilk hatayı hangi adımda yapmıştır?**",
 ["3. adımda",("1. adımda","Aynı yönlü kuvvetlerin toplanmayacağını düşünür; oysa sağa olan 9 N ve 6 N toplanır."),("2. adımda","Sola doğru kuvvetlerin birbirinden çıkarılması gerektiğini sanır; ikisi aynı yönlüdür."),("4. adımda","Yönü iki yandaki kuvvet sayısına göre arar; büyük toplam sağa olduğundan yön doğrudur.")],
 "İlk iki adımda aynı yönlü kuvvetler doğru toplanmıştır: sağa 15 N, sola 7 N. Bu iki toplam zıt yönlüdür, bu yüzden toplanmaz, çıkarılır: 15 − 7 = 8 N. İlk hata 3. adımdaki toplama işlemidir. Büyük toplam sağa olduğu için 4. adımdaki yön doğrudur.","P08","Çözüm adımları ve sayılar yalnız defterde yazar.",sira=True),
q("veri_yorumlama","KG15","görselli","orta","Fen laboratuvarında küçük bir metal halkaya iki dinamometre takılıyor. Nehir 1. dinamometreyi sola, Tuna 2. dinamometreyi sağa doğru çekiyor. Kırmızı çubukların ucu ölçülen değeri gösteriyor.\n\n**Dinamometrelerde okunan değerlere göre halkaya etki eden bileşke kuvvet hangisidir?**",
 ["3 N, sola",("11 N, sola","Dinamometrelerin zıt yönde çekildiğine bakmadan 7 ile 4'ü toplar."),("3 N, sağa","Farkı doğru bulur ama yönü küçük değeri gösteren dinamometreye verir."),("7 N, sola","Yalnız büyük değeri okur, sağdaki 4 N'u çıkarmaz.")],
 "1. dinamometre 7 N, 2. dinamometre 4 N göstermektedir. Halka zıt yönlerde çekildiği için kuvvetler çıkarılır: 7 − 4 = 3 N. Büyük kuvvet sola doğru olduğundan bileşke de sola doğrudur.","P09","Kuvvetlerin büyüklüğü dinamometre ölçeğinden okunur."),
q("karsilastirma","KG2","görselli","kolay","Lara, bir ucu tahtaya sabitlenmiş yayı iki kez itiyor. İki denemede yayın durumu aşağıdaki gibidir.\n\n**Lara'nın iki denemede uyguladığı kuvvetlerin hangi özelliği farklıdır?**",
 ["Büyüklüğü",("Yönü","İkinci yayın daha çok kısalmasını yön değişikliği sanır; el iki durumda da sola iter."),("Doğrultusu","Yayın boyundaki değişimi doğrultu değişimi sanır; iki kuvvet de yataydır."),("Uygulama noktası","El iki denemede de yayın serbest ucuna değer; elin sola kaymasını nokta değişimi sanır.")],
 "İki denemede de el yayın aynı ucuna değer ve onu yatay olarak sola iter. Bu yüzden uygulama noktası, doğrultu ve yön aynıdır. İkinci durumda yay daha çok sıkışmıştır; bu, uygulanan kuvvetin büyüklüğünün arttığını gösterir.","P10","Yayın ne kadar sıkıştığı ve elin yeri yalnız görselde görülür."),
q("hata_bulma","KG12","bağlam","kolay","Ozan, çekmeceyi açarken uyguladığı kuvveti bir kimlik kartına yazıyor. Öğretmeni kartı inceleyince iki bilginin yerinin karıştığını fark ediyor.\n\n**Kartın doğru olması için hangi iki özelliğin karşısına yazılanlar yer değiştirmelidir?**",
 ["Doğrultu ile yön",("Uygulama noktası ile yön","Kulpun bir yön bildirdiğini sanır; kulp kuvvetin uygulandığı yerdir."),("Büyüklük ile doğrultu","15 N'un kuvvetin çizgisini anlattığını sanır; newton büyüklük birimidir."),("Uygulama noktası ile büyüklük","Kulpun kuvvetin ne kadar olduğunu gösterdiğini düşünür; büyüklük sayı ve birimle yazılır.")],
 "Doğrultu kuvvetin üzerinde bulunduğu çizgidir; yatay ya da düşey olabilir. Yön ise bu çizginin hangi ucuna doğru olduğunu söyler; sola, sağa gibi. Ozan doğrultuya 'sola', yöne 'yatay' yazmıştır. Kulp uygulama noktasıdır, 15 N büyüklüktür; bunlar doğrudur.","P11","Yanlış yazılan satırlar yalnız karttan bulunur."),
q("varsayim","KG5","bağlam","orta","Bir markette Sevgi Hanım dolu alışveriş arabasını ileri doğru 35 N ile itiyor. Oğlu Atlas da yanında durup arabayı aynı yönde 10 N ile itiyor. Atlas bir süre sonra arabanın önüne geçiyor ve arabayı yine 10 N ile bu kez geri doğru itiyor.\n\n**Atlas yer değiştirince arabaya etki eden bileşke kuvvetin büyüklüğü nasıl değişir?**",
 ["20 N azalır.",("10 N azalır.","Yalnız Atlas'ın ileri itişinin kalktığını düşünür, geri itişini hesaba katmaz."),("25 N azalır.","Yeni bileşke olan 25 N'u azalma miktarı sanır."),("Değişmez.","Atlas'ın kuvvetinin büyüklüğü aynı kaldığı için bileşkenin de aynı kalacağını sanır.")],
 "Başlangıçta kuvvetler aynı yönlüdür: 35 + 10 = 45 N. Atlas öne geçince kuvveti zıt yönlü olur: 35 − 10 = 25 N. Bileşke 45 N'dan 25 N'a iner, yani 20 N azalır. Atlas'ın hem desteği kalkmış hem de karşı kuvveti eklenmiştir."),
q("siniflama","KG14","görselli","kolay","Öğretmen, evde yapılan dört işi gösterip bu işlerde elin uyguladığı kuvvetleri doğrultularına göre ayırmalarını istiyor.\n\n**Hangi işlerde uygulanan kuvvetin doğrultusu yataydır?**",
 ["2 ve 3",("1 ve 4","Düşey doğrultudaki kuvvetleri yatay sanır; kova yukarı kaldırılır, zımbaya aşağı bastırılır."),("1 ve 2","Doğrultuya değil, ikisinde de çekme yapıldığına bakar."),("3 ve 4","Doğrultuya değil, ikisinde de itme yapıldığına bakar.")],
 "Kova yukarı doğru kaldırılır, zımbaya aşağı doğru bastırılır; ikisinin doğrultusu düşeydir. Çekmece sola doğru çekilir, market arabası sağa doğru itilir. Yönleri farklı olsa da bu iki kuvvetin doğrultusu yataydır.","P13","Yapılan işler ve kuvvetlerin doğrultusu görselden belirlenir."),
q("tersine_dusunme","KG6","grafikli","zor","Bir oyuncak fabrikasında araba, her denemede sağa doğru 12 N büyüklüğünde bir kuvvetle çekiliyor. Aynı anda ikinci bir motor arabayı farklı büyüklükte kuvvetlerle sola çekiyor. Mühendis yalnız bileşke kuvvetleri grafiğe aktarıyor.\n\n**Sola çeken kuvvet hangi denemede en büyüktür ve kaç newtondur?**",
 ["2. denemede, 16 N",("2. denemede, 8 N","Bileşkenin sola olduğuna dikkat etmeden 12 − 4 işlemini yapar."),("4. denemede, 24 N","En uzun çubuğu seçip 12 ile 12'yi toplar; bu denemede sola çeken kuvvet yoktur."),("1. denemede, 17 N","Bileşke sağa 5 N iken 12 + 5 işlemini yapar; sola çeken kuvvet 7 N'dur.")],
 "Sağa hep 12 N uygulanır. 1. denemede bileşke 5 N sağa olduğundan sola kuvvet 7 N'dur. 2. denemede bileşke 4 N sola olduğundan sola kuvvet 12'den 4 N fazladır: 16 N. 3. denemede 12 N, 4. denemede 0 N'dur. En büyüğü 2. denemededir.","P14","Bileşke kuvvetin büyüklüğü ve yönü yalnız grafikte verilir."),
q("genelleme","KG10","bağlam","orta","Rüzgâr, \"Bir cisme etki eden iki kuvvetin bileşkesi, her zaman bu kuvvetlerin ikisinden de büyüktür.\" diyor. Öğretmeni bu genellemenin doğru olmadığını tablodaki durumlardan biriyle gösteriyor.\n\n**Öğretmen hangi durumu örnek vermiştir?**",
 ["2. durum",("1. durum","Kuvvetler aynı yönlüdür ve bileşke 8 N'dur; bu sonuç genellemeye uyar."),("3. durum","Kuvvetler eşit olduğu için genellemenin bozulduğunu sanır; bileşke 6 N ile ikisinden de büyüktür."),("4. durum","İlk kuvvetin küçük olmasına takılır; bileşke yine 6 N ile ikisinden de büyüktür.")],
 "Genellemeyi çürütmek için bileşkenin kuvvetlerden birinden küçük kaldığı tek örnek yeterlidir. 1, 3 ve 4. durumlarda kuvvetler aynı yönlüdür; bileşkeler 8, 6 ve 6 N olur. 2. durumda kuvvetler zıt yönlüdür: 6 − 2 = 4 N. Bu değer 6 N'dan küçüktür.","P15","Kuvvetlerin yönleri yalnız tablodan görülür.",sira=True),
q("tersine_dusunme","KG6","görselli","zor","İklim, bir cisme aynı doğrultuda etki eden üç kuvveti ve bileşkelerini kareli kâğıda çizmiş. Ancak kâğıda çay dökülünce üçüncü kuvvetin oku silinmiş.\n\n**Silinen kuvvetin oku nasıldır?**",
 ["Sola doğru 5 kare",("Sola doğru 6 kare","Yalnız 1. kuvveti hesaba katar: 4 + 2 = 6; sola olan 1 kareyi unutur."),("Sola doğru 1 kare","Bileşkenin yönünü sağa sanır: 4 − 1 − 1 = 2."),("Sağa doğru 5 kare","Büyüklüğü bulur ama bu durumda bileşkenin sağa 8 kare olacağını denetlemez.")],
 "Çizimde sağa 4 kare, sola 1 kare vardır; ikisi birlikte sağa 3 kare eder. Bileşke ise sola 2 karedir. Sağa 3 kareyi götürüp sola 2 kare bırakmak için üçüncü kuvvet sola 3 + 2 = 5 kare olmalıdır. Sağlama: sola 1 + 5 = 6, sağa 4, fark sola 2 karedir.","P16","Okların uzunluğu ve yönü kareler sayılarak bulunur."),
q("oncullu","KG3","öncüllü","orta","İnşaatta çalışan iki işçi, harç dolu kovayı iplerle yukarı çekiyor. Kovaya etki eden kuvvetler çizimde oklarla gösterilmiştir.\n\n**Bileşke kuvvetle ilgili**\n\nI. Doğrultusu düşeydir.\nII. Büyüklüğü 25 N'dur.\nIII. Yönü aşağı doğrudur.\n\n**ifadelerinden hangileri doğrudur?**",
 ["I ve II",("Yalnız I","Kuvvetlerin doğrultusunu görür ama 85 − 60 işlemini yapmaz."),("II ve III","Büyüklüğü bulur ama bileşkeyi ağırlığın yönünde sanır, doğrultuyu da gözden kaçırır."),("I, II ve III","Yönü denetlemeden üç ifadeyi de kabul eder; büyük toplam yukarı doğrudur.")],
 "Üç kuvvet de yukarı-aşağı çizgisi üzerindedir, bileşkenin doğrultusu düşeydir; I doğrudur. Yukarı toplam 45 + 40 = 85 N, aşağı 60 N'dur; fark 25 N olur, II doğrudur. Büyük toplam yukarı olduğundan bileşke yukarı doğrudur, III yanlıştır.","P17","Kuvvetlerin büyüklüğü ve yönü yalnız çizimde yer alır.",sira=True),
q("karar","KG13","uzun şıklı","zor","Üç kişi bir kanepeyi kaydırmaya çalışıyor. Her biri aynı doğrultuda 50 N büyüklüğünde kuvvet uyguluyor. Kanepeye etki eden bileşke kuvveti olabildiğince büyütmek istiyorlar.\n\n**Bunun için yapılacak değişiklik ve gerekçesi hangi seçenekte doğru verilmiştir?**",
 ["Mor kazaklı kanepenin sol yanına geçip sağa itmelidir; böylece üç kuvvet aynı yönlü olur.",("Mor kazaklı itmeyi bırakmalıdır; karşı kuvvet ortadan kalkınca bileşke en büyük değerini alır.","Karşı kuvvetin kalkması bileşkeyi 100 N yapar; üç kuvvet aynı yönlü olursa 150 N elde edilir."),("Beyaz kazaklı öne geçip sağa çekmelidir; çekme kuvveti itme kuvvetinden daha etkilidir.","İtme ile çekmenin farklı sonuç verdiğini sanır; yön ve büyüklük aynı kaldığı için bileşke yine 50 N'dur."),("Sarı kazaklı da mor kazaklı gibi sola itmelidir; aynı yerdeki kuvvetler birbirini güçlendirir.","Aynı yerde durmayı aynı yönde itmek sanır; bu durumda sola 100 N, sağa 50 N olur ve bileşke yine 50 N'dur.")],
 "Şu anda beyaz kazaklı ile sarı kazaklı sağa, mor kazaklı sola kuvvet uygular; bileşke 100 − 50 = 50 N'dur. Mor kazaklı yalnız bırakırsa bileşke 100 N olur. O da sağa iterse üç kuvvet aynı yönlü olur ve bileşke 150 N ile en büyük değerini alır.","P18","Kimin hangi yöne kuvvet uyguladığı yalnız görselden anlaşılır."),
q("dallanmis_agac","KG18","görselli","zor","Beren, kuvvet konusundaki bilgisini bir karar ağacıyla sınıyor. Her kutudaki ifade doğruysa D, yanlışsa Y yolundan ilerliyor ve hiç hata yapmadan bir çıkışa ulaşıyor.\n\n**Beren hangi çıkışa ulaşmıştır?**",
 ["2. çıkış",("1. çıkış","Yön ile doğrultuyu aynı kavram sanarak üst kutudan D yoluna gider."),("3. çıkış","Zıt yönlü kuvvetlerde bileşkenin küçük kuvvetin yönünde olduğunu sanıp ilk kutuda Y yolunu seçer."),("4. çıkış","İlk ifadeyi yanlış sayar, bileşkenin tek kuvvet gibi etki ettiğini de kabul etmez.")],
 "İlk ifade doğrudur: zıt yönlü iki kuvvetin bileşkesi büyük kuvvetin yönündedir; D yolu izlenir. Üst kutudaki ifade yanlıştır: doğrultu kuvvetin çizgisi, yön ise bu çizgi üzerinde hangi tarafa olduğudur; Y yolu izlenir. Bu yol 2. çıkışa götürür.","P19","İfadeler ve yollar yalnız ağaçta bulunur.",sira=True),
q("karar","KG8","bağlam","zor","Bir film setinde kamera arabası raylar üzerinde çekilecektir. Yönetmen, arabaya etki eden bileşke kuvvetin tam olarak 30 N ve sağa doğru olmasını istiyor. Elinde aynı doğrultuda çalışan dört motor vardır.\n\n**Yönetmen hangi motorları birlikte çalıştırmalıdır?**",
 ["M1, M2 ve M3",("M3 ve M4","Yönlere bakmadan 25 ile 5'i toplar; gerçekte bileşke 20 N sola olur."),("M2 ve M4","M4'ün sola çektiğini sanıp 35 − 5 işlemini yapar; ikisi de sağa çeker, bileşke 40 N olur."),("M1, M2, M3 ve M4","Bileşkenin 30 N'dan küçük olmamasını yeterli sayar; bu seçimde 35 N elde edilir.")],
 "M1 ile M2 birlikte sağa 20 + 35 = 55 N uygular. M3 sola 25 N uyguladığı için bileşke 55 − 25 = 30 N ve sağa olur. M2 ile M4 40 N sağa, M3 ile M4 20 N sola, dört motor birlikte 35 N sağa bileşke verir.","P20","Motorların kuvveti ve yönü yalnız tabloda verilir."),
q("siniflama","KG14","görselli","kolay","Oyun parkındaki dört ikili, birer eşyaya aynı doğrultuda iki kuvvet uyguluyor. Durumlar yıldız, üçgen, daire ve kare ile işaretlenmiştir.\n\n**Hangi durumda bileşke kuvvet, iki kuvvetin büyüklükleri çıkarılarak bulunur?**",
 ["Yalnız üçgenle işaretli durumda",("Üçgen ve daireyle işaretli durumlarda","Vagonun iki yanında duran çocukların zıt yönde kuvvet uyguladığını sanır; ikisi de sağa hareket ettirir."),("Yıldız ve kareyle işaretli durumlarda","Aynı yönlü kuvvetlerin çıkarılacağını düşünür, kuralı ters kurar."),("Yalnız daireyle işaretli durumda","İten ile çekeni zıt yönlü sayar; yastıktaki zıt çekişi görmez.")],
 "Büyüklükler, kuvvetler zıt yönlü olduğunda çıkarılır. Yastığın iki ucundan çeken çocuklar zıt yönlere kuvvet uygular. Arabayı iten iki çocuk, vagonu iten ve çeken çocuklar, kızağı çeken iki çocuk ise eşyayı aynı yöne götürmeye çalışır; bu üç durumda kuvvetler toplanır.","P21","Çocukların hangi yöne kuvvet uyguladığı görselden belirlenir."),
q("temsil_donusumu","KG7","görselli","kolay","Nil, bir dolabı sol yanından 30 N büyüklüğünde kuvvetle sağa itiyor. Kardeşi aynı anda dolabı sağ yanından 45 N büyüklüğünde kuvvetle sola itiyor. Nil bu durumu ölçekli oklarla çizmek istiyor.\n\n**Çizimlerden hangisi bu durumu doğru gösterir?**",
 ["L",("K","Büyüklükleri yazar ama yönleri değiştirir; 45 N sağa gösterilmiştir."),("M","Kardeşinin de sağa ittiğini düşünür; iki ok aynı yöndedir."),("N","Yönler doğrudur ama 30 N ile 45 N eşit uzunlukta oklarla çizilmiştir.")],
 "Nil'in 30 N'luk kuvveti sağa, kardeşinin 45 N'luk kuvveti sola doğru çizilmelidir. Ölçekli çizimde büyük kuvvetin oku daha uzun olur. Bu iki koşulu birlikte sağlayan çizim L'dir. N'de yönler doğru olsa da okların boyu eşittir.","P22","Okların yönü ve uzunluğu yalnız çizimlerde görülür."),
q("gerekli_bilgi","KG9","bağlam","kolay","Bir laboratuvarda robot kola şu komut veriliyor: \"Düğmenin tam ortasına, yatay doğrultuda, 3 N büyüklüğünde kuvvet uygula.\" Robot, komutta eksik bilgi olduğu için çalışmıyor.\n\n**Komuta kuvvetin hangi özelliği eklenmelidir?**",
 ["Yönü",("Büyüklüğü","Büyüklük komutta 3 N olarak verilmiştir; newtonu yalnız birim sanıp büyüklük saymaz."),("Doğrultusu","Yatay sözcüğünü yön sanıp doğrultunun eksik olduğunu düşünür."),("Uygulama noktası","Düğmenin ortası uygulama noktasıdır; bu bilginin yalnız düğmeyi tanıttığını sanır.")],
 "Bir kuvveti tam anlatmak için dört özellik gerekir. Komutta uygulama noktası (düğmenin ortası), doğrultu (yatay) ve büyüklük (3 N) vardır. Yatay doğrultuda kuvvet sağa da sola da olabilir; hangisi olduğu yazmadığı için yön eksiktir."),
q("grafik_yorumlama","KG3","grafikli","orta","Robot güreşinde kırmızı ve mavi robot, aralarındaki bloğu zıt yönlerde itiyor. Hakem, iki robotun uyguladığı kuvvetleri her on saniyede bir kaydediyor.\n\n**Bloğa etki eden bileşke kuvvetle ilgili**\n\nI. 10. saniyede 40 N büyüklüğündedir.\nII. 20. saniyede 10. saniyedekinden büyüktür.\nIII. 30. saniyede yönü sola doğrudur.\n\n**ifadelerinden hangileri doğrudur?**",
 ["I ve III",("Yalnız I","30. saniyede mavi çizginin üste geçtiğini, yani yönün değiştiğini fark etmez."),("I ve II","20. saniyede iki kuvvet de arttığı için bileşkenin de arttığını sanır."),("II ve III","Bileşke yerine kırmızı robotun kuvvetindeki artışa bakar, 300 − 260 farkını da hesaplamaz.")],
 "10. saniyede 300 − 260 = 40 N, I doğrudur. 20. saniyede 320 − 300 = 20 N'dur; iki kuvvet arttığı hâlde fark azalmıştır, II yanlıştır. 30. saniyede mavi 340 N, kırmızı 310 N uygular; mavi sola ittiği için bileşke 30 N sola olur, III doğrudur.","P24","Robotların her andaki kuvveti yalnız grafikten okunur.",sira=True),
q("genelleme","KG18","uzun şıklı","orta","Merve, okul panosu için \"Bileşke kuvvet nedir?\" başlıklı bir afiş hazırlıyor. Afişe yazacağı açıklamayı seçmek için dört arkadaşından birer cümle alıyor.\n\n**Merve hangi cümleyi seçmelidir?**",
 ["Bir cisme etki eden kuvvetlerin hepsinin yaptığı etkiyi tek başına yapabilen kuvvettir.",("Bir cisme etki eden kuvvetlerden en büyük olanı ve cismin hareketini belirleyenidir.","Küçük kuvvetlerin etkisini yok sayar; bileşke var olan kuvvetlerden biri olmak zorunda değildir."),("Bir cisme etki eden kuvvetlerin, yönlerine bakılmadan bulunan toplam büyüklüğüdür.","Yönü hesaba katmaz; zıt yönlü kuvvetlerde büyüklükler toplanmaz, çıkarılır."),("Bir cisme etki eden kuvvetlere sonradan eklenen ve onları güçlendiren yeni kuvvettir.","Bileşkeyi dışarıdan eklenen ayrı bir kuvvet sanır; bileşke var olan kuvvetlerin ortak etkisidir.")],
 "Bileşke kuvvet, birden çok kuvvetin cisim üzerindeki ortak etkisini tek başına gösteren kuvvettir. Dışarıdan eklenen yeni bir kuvvet ya da kuvvetlerin en büyüğü değildir. Bulunurken yön hesaba katılır: aynı yönlüler toplanır, zıt yönlülerin farkı alınır."),
]

T+=[
q("model_benzetme","KG12","görselli","orta","Kıvanç, bileşke kuvveti anlatmak için özdeş lastiklerle bir model yapıyor. Bütün lastikler eşit miktarda gerilmiştir ve her biri bloğa eşit büyüklükte kuvvet uygular. Blok parmakla tutulmaktadır.\n\n**Modellerde lastiklerin bloğa uyguladığı bileşke kuvvetler nasıl sıralanır?**",
 ["1 < 2 < 3",("1 = 3 < 2","Yalnız lastik sayısına bakar: iki, üç ve iki lastik vardır."),("1 < 2 = 3","Yalnız sağdaki lastikleri sayar, 2. modelde soldaki lastiği unutur."),("3 < 2 < 1","Karşılıklı lastiklerin bileşkeyi büyüttüğünü sanır, ilişkiyi ters kurar.")],
 "Bir lastiğin kuvvetine 1 birim diyelim. 1. modelde solda ve sağda birer lastik vardır, bileşke 0 olur. 2. modelde sağda 2, solda 1 lastik vardır, bileşke 1 birimdir. 3. modelde yalnız sağda 2 lastik vardır, bileşke 2 birimdir. Sıralama 1 < 2 < 3 olur.","P26","Lastiklerin sayısı ve bağlandığı taraf yalnız görselde bulunur."),
q("karsilastirma","KG1","uzun şıklı","zor","İki yelken kulübü, teknelerine etki eden kuvvetleri kareli kâğıda çiziyor. Kulüpler farklı ölçek kullanmıştır. Antrenör iki çizimi yan yana koyup bileşke kuvvetleri karşılaştırıyor.\n\n**Antrenörün ulaşması gereken doğru sonuç hangisidir?**",
 ["İkisi de sağa ve 10 N'dur; kare sayıları farklı olsa da ölçekler farkı kapatır.",("K'nin bileşkesi daha büyüktür; çünkü oklarının farkı 5 kare, L'ninki 2 karedir.","Yalnız kareleri sayar, bir karenin K'de 2 N, L'de 5 N olduğunu gözden kaçırır."),("L'nin bileşkesi daha büyüktür; çünkü bir kare K'de 2 N, L'de 5 N gösterir.","Yalnız ölçeği karşılaştırır, okların kaç kare olduğunu hesaba katmaz."),("İkisinin de bileşkesi sağa ve 30 N'dur; çünkü iki çizimde de oklar toplanır.","L'de 4 + 2 = 6 kareyi 5 ile çarpıp 30 N bulur; zıt yönlü oklar toplanmaz.")],
 "K'de sağa 6, sola 1 kare vardır; fark 5 kare, 5 × 2 = 10 N sağa eder. L'de sağa 4, sola 2 kare vardır; fark 2 kare, 2 × 5 = 10 N sağa eder. Kare sayıları farklıdır ama ölçekler de farklı olduğu için iki bileşke eşittir.","P27","Okların kare sayısı ve ölçekler yalnız çizimde verilir."),
q("tersine_dusunme","KG13","bağlam","zor","Üç arkadaş, bahçedeki kum torbasını aynı doğrultuda 20 N, 30 N ve 40 N büyüklüğünde kuvvetlerle itecektir. Her biri torbanın sağına ya da soluna geçebiliyor ve üçü de itmek zorundadır.\n\n**Torbaya etki eden bileşke kuvvetin büyüklüğü en az kaç newton olabilir?**",
 ["10 N",("0 N","Zıt yönlü kuvvetlerin her zaman birbirini götürdüğünü sanır; 20 + 30, 40'a eşit değildir."),("30 N","40 N ile 20 N'u aynı yöne koyar, 30 N'u çıkarır: 60 − 30; daha küçük durumu denemez."),("50 N","40 N ile 30 N'u toplayıp yalnız en küçük kuvveti karşı yöne koyar: 70 − 20.")],
 "Bileşkenin küçük olması için iki taraftaki toplamlar birbirine en yakın olmalıdır. 20 + 30 = 50 N bir yöne, 40 N öbür yöne uygulanırsa fark 10 N olur. Öteki dizilişlerde 60 − 30 = 30 N, 70 − 20 = 50 N ve hepsi aynı yöndeyken 90 N bulunur. En küçük değer 10 N'dur.",sira=True),
q("oncullu","KG6","öncüllü","zor","Tolga, bir kutuya aynı doğrultuda iki kuvvet uyguluyor. Üç denemesini tabloya yazarken ikinci kuvvetin ve bileşkenin yalnız büyüklüğünü kaydetmiş, yönlerini not etmeyi unutmuş.\n\n**Tolga'nın kaydına göre**\n\nI. 1. denemede ikinci kuvvet sola doğrudur.\nII. 2. denemede iki kuvvet aynı yönlüdür.\nIII. 3. denemede bileşke kuvvet sola doğrudur.\n\n**çıkarımlarından hangileri yapılabilir?**",
 ["I, II ve III",("Yalnız II","Yalnız toplama yapılan denemeyi çözer; farktan yön bulunabileceğini görmez."),("I ve II","3. denemede ikinci kuvvetin birinciden büyük olduğunu fark etmez, bileşkeyi sağa sanır."),("II ve III","1. denemede 8 − 5 = 3 işleminin zıt yön anlamına geldiğini fark etmez.")],
 "1. denemede bileşke 8 − 5 = 3 N'dur; fark alındığı için ikinci kuvvet sola doğrudur, I yapılabilir. 2. denemede 8 + 5 = 13 N'dur; kuvvetler aynı yönlüdür, II yapılabilir. 3. denemede 12 − 8 = 4 N'dur; ikinci kuvvet sola ve daha büyük olduğundan bileşke sola doğrudur, III de yapılabilir.","P29","Yönler tablodaki büyüklüklerden çıkarılır.",sira=True),
q("neden_sonuc","KG17","uzun şıklı","kolay","Mert ile Derya, cam kapının iki yanından aynı anda kapıyı itiyor. Elleri aynı yüksekliktedir. Kapı bir süre sonra bir yana doğru açılıyor.\n\n**Kapının açıldığı yön ve nedeni hangisidir?**",
 ["Sola açılır; çünkü Derya'nın sola doğru kuvveti 15 N daha büyüktür.",("Sağa açılır; çünkü Mert'in sağa doğru kuvveti 15 N daha büyüktür.","Kişilerin adlarının altındaki değerleri karıştırır; Mert 25 N, Derya 40 N uygular."),("Sola açılır; çünkü iki kuvvet birleşip 65 N büyüklüğünde olur.","Yönü doğru bulur ama zıt yönlü kuvvetleri toplar."),("Sağa açılır; çünkü Derya kapının sağ tarafında durmaktadır.","Kişinin durduğu tarafı kuvvetin yönü sanır; Derya kapıyı sola iter.")],
 "Mert kapıyı sağa 25 N, Derya sola 40 N ile iter. Kuvvetler zıt yönlüdür, bileşke 40 − 25 = 15 N olur ve büyük kuvvetin yönünde, yani sola doğrudur. Bu yüzden kapı sola doğru açılır.","P30","Kimin hangi yandan ve kaç newton ile ittiği görselden okunur."),
q("dy_dizisi","KG5","görselli","orta","Defne, üç kuvvetin etkisindeki K kutusu için üç cümle yazıyor ve cümleleri doğru (D) ya da yanlış (Y) diye değerlendiriyor.\n\n1. K'ye etki eden bileşke kuvvet 10 N ve sağa doğrudur.\n2. Sola doğru olan kuvvet kaldırılırsa bileşke 19 N olur.\n3. 12 N'luk kuvvet sola çevrilirse bileşke yine sağa doğru olur.\n\n**Doğru değerlendirme sırası hangisidir?**",
 ["D, D, Y",("D, D, D","12 N sola dönünce sola toplamın 21 N olduğunu hesaplamaz."),("D, Y, Y","Kuvvet kaldırılınca bileşkenin azalacağını sanır; karşı kuvvet kalkınca bileşke büyür."),("Y, D, Y","İlk durumda 9 N'u yalnız 12 N'dan çıkarıp 3 N bulur, 7 N'u unutur.")],
 "Sağa 12 + 7 = 19 N, sola 9 N uygulanır; bileşke 10 N sağa olur, 1. cümle doğrudur. Sola olan kuvvet kalkarsa 19 N kalır, 2. cümle doğrudur. 12 N sola çevrilirse sola 21 N, sağa 7 N olur; bileşke 14 N soladır, 3. cümle yanlıştır.","P31","Kuvvetlerin büyüklüğü ve yönü yalnız çizimde verilir."),
q("genelleme","KG14","bağlam","kolay","Büyüklükleri sabit olan iki kuvvet, bir cisme aynı doğrultuda uygulanıyor.\n\n**Bileşke kuvvet hangi durumda en büyük değerini alır?**",
 ["İki kuvvet aynı yönlü olduğunda",("İki kuvvet zıt yönlü olduğunda","Zıt çekişte kuvvetlerin birbirini güçlendirdiğini sanır; oysa büyüklükler çıkarılır."),("İki kuvvet eşit büyüklükte olduğunda","Eşitliğin bileşkeyi büyüttüğünü sanır; kuvvetler zıt yönlüyse bileşke sıfır bile olabilir."),("İki kuvvet cismin farklı yanlarına uygulandığında","Uygulama yerini yön sanır; farklı yanlardan aynı yöne de zıt yöne de kuvvet uygulanabilir.")],
 "Aynı doğrultudaki kuvvetler aynı yönlüyse büyüklükleri toplanır, zıt yönlüyse çıkarılır. Toplam her zaman farktan büyük olduğu için bileşke en büyük değerini kuvvetler aynı yönlüyken alır.",baglam=False),
q("model_benzetme","KG12","görselli","orta","Doruk, bileşke kuvveti sayı şeridinde gösteriyor. Sıfırdan başlıyor, her kuvvet için o kuvvetin yönünde büyüklüğü kadar ilerliyor. Şeritte 1 birim 1 N'u gösteriyor.\n\n**Doruk'un gösterdiği üç kuvvetin bileşkesi hangisidir?**",
 ["2 N, sağa",("20 N, sağa","Okların uzunluklarını yönlerine bakmadan toplar: 6 + 9 + 5."),("5 N, sağa","Yalnız son okun uzunluğunu bileşke sanır."),("3 N, sola","İkinci adımda durur, son kuvveti eklemez.")],
 "Birinci ok 0'dan sağa 6'ya, ikinci ok 9 birim sola giderek sıfırın solundaki 3'e, üçüncü ok 5 birim sağa giderek sıfırın sağındaki 2'ye ulaşır. Başlangıç ile varış arasındaki fark bileşkeyi verir: 2 N, sağa. İşlemle de 6 + 5 − 9 = 2 N bulunur.","P33","Adımların başlangıç ve bitiş yerleri yalnız şeritten okunur."),
q("gerekli_bilgi","KG9","bağlam","orta","Can ile Efe, bir battaniyeyi iki ucundan tutup çekiyor. Babaları, battaniyeye etki eden bileşke kuvvetin yönünü söylemek istiyor ama elinde kuvvetlerle ilgili hiçbir ölçüm yok.\n\n**Bileşkenin yönünü kesin bulmak için hangi bilgi tek başına yeterlidir?**",
 ["Efe'nin uyguladığı kuvvetin Can'ınkinden büyük olduğu",("İki kuvvetin büyüklükleri toplamının 60 N olduğu","Toplamın yönü belirlediğini sanır; 60 N, iki kişi arasında farklı biçimlerde paylaşılabilir."),("Can'ın uyguladığı kuvvetin 25 N olduğu","Tek kuvvetle yön bulunacağını sanır; Efe'ninki bilinmeden karşılaştırma yapılamaz."),("İki kuvvetin de yatay doğrultuda olduğu","Doğrultuyu yön sanır; yatay çizgide bileşke sağa da sola da olabilir.")],
 "Çocuklar battaniyeyi zıt yönlerde çeker; Can solda, Efe sağdadır. Zıt yönlü iki kuvvette bileşke büyük olanın yönündedir. Bu yüzden hangisinin büyük olduğunu bilmek yeterlidir: Efe'ninki büyükse bileşke sağa doğrudur. Toplam ya da tek kuvvet bu bilgiyi vermez.","P34","Çocukların zıt yönlerde çektiği yalnız görselden anlaşılır."),
q("temsil_donusumu","KG7","grafikli","zor","Bir tersanede vincin taşıdığı yüke üç gün boyunca aynı doğrultuda kuvvetler uygulanıyor. Mühendis her günün bileşke kuvvetini grafikte gösteriyor.\n\n**Hangi kayıt grafikteki üç günün hepsine uyar?**",
 ["1. gün 9 N sağa, 5 N sola; 2. gün 2 N sağa, 8 N sola; 3. gün 7 N sağa, 7 N sola",("1. gün 9 N sağa, 5 N sola; 2. gün 8 N sağa, 2 N sola; 3. gün 7 N sağa, 7 N sola","2. günde farkın 6 N olduğuna bakar, çubuğun sola uzandığını gözden kaçırır."),("1. gün 1 N sağa, 3 N sağa; 2. gün 2 N sola, 4 N sola; 3. gün 7 N sağa, 7 N sağa","3. günde eşit kuvvetlerin her zaman sıfır verdiğini sanır; aynı yönlü 7 N'lar 14 N eder."),("1. gün 9 N sola, 5 N sağa; 2. gün 2 N sağa, 8 N sola; 3. gün 7 N sağa, 7 N sola","1. günde farkı doğru bulur ama yönü ters alır; 9 N sola olursa bileşke sola çıkar.")],
 "Grafikte bileşkeler 1. gün 4 N sağa, 2. gün 6 N sola, 3. gün sıfırdır. 9 − 5 = 4 N sağa, 8 − 2 = 6 N sola ve 7 − 7 = 0 değerlerini veren kayıt üç güne de uyar. Eşit iki kuvvetin sıfır vermesi için zıt yönlü olmaları gerekir.","P35","Bileşkelerin yönü ve büyüklüğü yalnız grafikte bulunur."),
q("neden_sonuc","KG14","bağlam","kolay","İki temizlik görevlisi, spor salonundaki minderi aynı yönde 60 N ve 75 N büyüklüğünde kuvvetlerle itiyor. Ertesi gün bir görevli gelmiyor. Öteki görevli, minderi tek başına iterek bir önceki günle aynı etkiyi oluşturmak istiyor.\n\n**Görevli mindere nasıl bir kuvvet uygulamalıdır?**",
 ["Aynı yönde 135 N",("Aynı yönde 75 N","Büyük olan kuvvetin tek başına aynı etkiyi yapacağını sanır, 60 N'u eklemez."),("Aynı yönde 15 N","Aynı yönlü kuvvetleri çıkarır: 75 − 60."),("Zıt yönde 135 N","Toplamı bulur ama ortak etkinin kuvvetlerle aynı yönde olması gerektiğini unutur.")],
 "İki kuvvetin etkisini tek başına yapan kuvvet bileşke kuvvettir. Kuvvetler aynı yönlü olduğu için toplanır: 60 + 75 = 135 N. Bileşke bu kuvvetlerle aynı yönde olur; tek görevli aynı yönde 135 N uygulamalıdır."),
q("varsayim","KG6","görselli","zor","Bir yaprağı taşıyan karıncaların her biri yaprağı 1 birim kuvvetle çekiyor. Biyoloji kulübündeki Asya, bileşke kuvvetin sola doğru 1 birim olabilmesi için kaç karıncanın taraf değiştirmesi gerektiğini düşünüyor.\n\n**Sağdaki karıncalardan kaçı sola geçmelidir?**",
 ["2",("1","Bileşkenin 1 birim olmasını 1 karıncanın geçmesi sanır; bu durumda sağda 4, solda 3 karınca olur."),("3","Yalnız farkın 3 olduğuna bakar; üç karınca geçerse solda 5, sağda 2 olur ve bileşke 3 birim çıkar."),("4","Farkı 3, istenen bileşkeyi 1 alıp toplar; geçen karıncanın iki tarafı birden değiştirdiğini unutur.")],
 "Sağda 5, solda 2 karınca vardır. Bir karınca taraf değiştirince sağ 1 azalır, sol 1 artar. İki karınca geçerse sağda 3, solda 4 karınca olur ve bileşke sola 1 birim çıkar. Bir karınca geçerse bileşke hâlâ sağa 1 birimdir.","P37","Sağdaki ve soldaki karıncalar yalnız görselden sayılır.",sira=True),
q("oncullu","KG2","öncüllü","kolay","Sude, özdeş K ve L kutularına birer kuvvet uyguluyor ve kuvvetleri aynı ölçekle çiziyor. Sonra bu iki kuvvetin hangi özelliklerinin aynı olduğunu listeliyor.\n\n**Bu iki kuvvetin**\n\nI. doğrultusu\nII. yönü\nIII. büyüklüğü\n\n**özelliklerinden hangileri aynıdır?**",
 ["I ve III",("Yalnız III","Oklar farklı tarafa baktığı için doğrultunun da farklı olduğunu sanır."),("I ve II","İki ok da yatay olduğu için yönlerini aynı sayar, büyüklük etiketlerine bakmaz."),("I, II ve III","Okların ters tarafa baktığını fark etmez.")],
 "İki ok da yatay bir çizgi üzerindedir, doğrultular aynıdır. İkisi de 10 N'dur ve okların boyu eşittir, büyüklükler aynıdır. K'ye etki eden kuvvet sağa, L'ye etki eden kuvvet sola doğrudur; yönler farklıdır.","P38","Okların yönü ve büyüklüğü yalnız çizimde görülür.",sira=True),
q("gorus_degerlendirme","KG4","görselli","orta","Üç öğrenci, bir sandığa etki eden bileşke kuvveti farklı yollardan hesaplıyor.\nAda: \"15'ten 6'yı çıkarırım, kalan 9'dan da 4'ü çıkarırım.\"\nBora: \"6 ile 4'ü toplarım, bulduğumu 15'ten çıkarırım.\"\nCemre: \"15'ten 6'yı çıkarırım, kalana 4'ü eklerim.\"\n\n**Hangi öğrencilerin yolu doğru sonuca götürür?**",
 ["Ada ve Bora",("Yalnız Bora","Tek doğru yolun önce toplamak olduğunu sanır; sırayla çıkarmak da aynı sonucu verir."),("Ada ve Cemre","İkisinin ilk işlemi aynı olduğu için sonuçlarını da aynı sanır; Cemre 13 N bulur."),("Bora ve Cemre","İkisinin de toplama yaptığına bakar; Cemre'nin eklediği 4 N sola doğrudur, çıkarılmalıdır.")],
 "Çizimde sağa 15 N, sola 6 N ve 4 N vardır. Ada 15 − 6 − 4 = 5 N, Bora 15 − (6 + 4) = 5 N bulur; ikisi de doğrudur. Cemre sola olan 4 N'u eklediği için 13 N bulur ve yanılır. Bileşke 5 N ve sağa doğrudur.","P39","Kuvvetlerin yönü yalnız çizimden anlaşılır."),
q("karar","KG8","bağlam","zor","Bir kurye robotu rüzgâra karşı yol alacaktır. Güvenlik için iki koşul konmuştur: Robota etki eden bileşke kuvvet ileri yönde 20 N ile 30 N arasında olmalı, motorlardan hiçbiri 20 N'dan büyük kuvvet uygulamamalıdır.\n\n**Tablodaki robotlardan hangisi iki koşulu birden sağlar?**",
 ["K",("L","Bileşkesi 28 N olduğu için seçer; 1. motorunun 25 N uyguladığını gözden kaçırır."),("M","Motorlar 20 N'un altındadır ama 19 + 18 − 4 = 33 N bileşke sınırı aşar."),("N","Rüzgârı hesaba katmaz ya da yalnız motorlara bakar; bileşke 15 + 14 − 12 = 17 N'dur.")],
 "Her robotta iki motorun toplamından rüzgârın kuvveti çıkarılır. K: 18 + 16 − 10 = 24 N, L: 25 + 12 − 9 = 28 N, M: 19 + 18 − 4 = 33 N, N: 15 + 14 − 12 = 17 N. Bileşkesi 20-30 N arasında olanlar K ve L'dir. L'nin 1. motoru 25 N uyguladığı için elenir, K kalır.","P40","Motor ve rüzgâr kuvvetleri yalnız tabloda verilir."),
q("karsilastirma","KG1","görselli","kolay","Bir stadyumda çimleri düzeltmek için ağır bir silindir itiliyor. Bütün görevliler silindire eşit büyüklükte ve aynı yönde kuvvet uygulamaktadır.\n\n**2. durumdaki bileşke kuvvet, 1. durumdakinin kaç katıdır?**",
 ["3 katı",("2 katı","Sonradan gelen iki kişiyi kat sayısı sanır; ilk görevliyi hesaba katmaz."),("Eşit","Herkes eşit kuvvet uyguladığı için bileşkenin değişmediğini düşünür."),("Üçte biri","Kuvvetin kişiler arasında bölündüğünü sanır; aynı yönlü kuvvetler toplanır.")],
 "1. durumda bir görevli, 2. durumda üç görevli aynı yönde iter. Bir görevlinin kuvvetine F dersek 1. durumda bileşke F, 2. durumda F + F + F olur. Aynı yönlü kuvvetler toplandığı için bileşke 3 katına çıkar.","P41","İki durumdaki görevli sayısı yalnız görselden bulunur."),
q("tersine_dusunme","KG6","görselli","zor","Tahta bir bloğun soluna bir, sağına iki dinamometre bağlanmıştır. Sağdaki iki dinamometre birbirine eşit değer gösteriyor ama ölçekleri kâğıtla kapatılmış. Bloğa etki eden bileşke kuvvetin 2 N ve sağa doğru olduğu biliniyor.\n\n**Kapalı dinamometrelerden her biri kaç newton gösterir?**",
 ["4 N",("2 N","6 − 2 = 4 N'u ikiye böler; bileşke sağa olduğundan sağdaki toplam 6'dan büyük olmalıdır."),("3 N","Bileşkeyi unutup soldaki 6 N'u ikiye böler; bu durumda bileşke sıfır olurdu."),("8 N","Sağdaki toplamı doğru bulur ama iki dinamometreye paylaştırmaz.")],
 "Soldaki dinamometre 6 N gösterir. Bileşke 2 N sağa olduğuna göre sağa çeken toplam kuvvet 6 + 2 = 8 N'dur. Sağdaki iki dinamometre eşit değer gösterdiği için her biri 8 ÷ 2 = 4 N gösterir. Sağlama: 4 + 4 − 6 = 2 N, sağa.","P42","Soldaki değer dinamometre ölçeğinden okunur.",sira=True),
q("oncullu","KG9","öncüllü","zor","Bir rüzgâr tünelinde model uçağa aynı doğrultuda iki kuvvet etki ediyor. Kayıtta yalnız şu bilgiler var: Bileşke kuvvet 4 N ve sağa doğru, kuvvetlerden biri 10 N büyüklüğünde. 10 N'luk kuvvetin yönü yazılmamış.\n\n**Öteki kuvvet**\n\nI. 6 N, sola\nII. 14 N, sağa\nIII. 6 N, sağa\n\n**değerlerinden hangileri olabilir?**",
 ["I ve II",("Yalnız I","10 N'luk kuvvetin yalnız sağa olabileceğini düşünür, sola olma durumunu denemez."),("Yalnız II","10 N'luk kuvveti sola sayıp tek durumla yetinir, sağa olma durumunu denemez."),("I ve III","6 N'un yönünü önemsemez; 10 N ile 6 N aynı yönlü olsa bileşke 16 N olurdu.")],
 "10 N sağa ise bileşkenin 4 N sağa olması için öteki kuvvet 6 N sola olmalıdır: 10 − 6 = 4; I olabilir. 10 N sola ise öteki kuvvet 14 N sağa olmalıdır: 14 − 10 = 4; II olabilir. 6 N sağa olursa bileşke 16 N sağa ya da 4 N sola çıkar; III olamaz.",sira=True),
q("gorsel_yorumlama","KG15","görselli","orta","Bilim merkezindeki yelkenli araba, pervanelerin rüzgârıyla itiliyor. Her pervanenin altında, çalıştığı zaman yelkene uyguladığı kuvvet yazıyor. Araba bir takozla tutulmaktadır.\n\n**Bu anda pervanelerin yelkene uyguladığı bileşke kuvvet hangisidir?**",
 ["24 N, sağa",("9 N, sağa","Üç pervaneyi de çalışıyor sayar: 12 + 12 − 15."),("39 N, sağa","Bütün değerleri toplar; duran pervaneyi ve yönünü gözden kaçırır."),("15 N, sola","Yalnız en büyük değere bakar; o pervane çalışmamaktadır.")],
 "Soldaki iki pervanenin kurdeleleri sağa doğru uçuşmaktadır; ikisi de çalışır ve yelkeni sağa iter. Sağdaki pervanenin kanatları durur, kurdelesi aşağı sarkar; kuvvet uygulamaz. Bileşke 12 + 12 = 24 N ve sağa doğrudur.","P44","Hangi pervanenin çalıştığı kurdelelerden anlaşılır."),
q("varsayim","KG5","grafikli","kolay","Dört öğrenci, ağır bir sırayı aynı yönde iterek sınıfın arkasına götürüyor. Uyguladıkları kuvvetler grafikte verilmiştir. İçlerinden biri itmeyi bırakınca bileşke kuvvet 60 N oluyor.\n\n**İtmeyi bırakan öğrenci kimdir?**",
 ["Efe",("Naz","Toplamı bulmadan karar verir; Naz bırakırsa 75 N kalır."),("Su","Kendisi dışındakileri eksik toplar; Su bırakırsa 80 N kalır."),("Kaan","En küçük kuvveti uygulayanın bıraktığını sanır; Kaan bırakırsa 85 N kalır.")],
 "Kuvvetler aynı yönlü olduğu için toplanır: 25 + 40 + 20 + 15 = 100 N. Bileşke 60 N'a düştüğüne göre kalkan kuvvet 100 − 60 = 40 N'dur. Grafikte 40 N uygulayan öğrenci Efe'dir.","P45","Öğrencilerin kuvvetleri yalnız grafikten okunur."),
q("genelleme","KG14","bağlam","zor","Bir bilişim öğrencisi, girilen kuvvetlere göre bileşke kuvveti hesaplayan bir program yazıyor. Üç denemede programın doğru çalıştığını görüyor. Sonra 5 N sağa, 2 N sola ve 8 N sola değerlerini giriyor.\n\n**Program aynı kuralla çalıştığına göre ekranda ne görünür?**",
 ["5 N sola",("15 N sola","Üç sayıyı da toplar; 1. denemedeki kuralı zıt yönlü kuvvetlere de uygular."),("11 N sağa","Yalnız 2 N'u çıkarır, sola olan 8 N'u ekler: 5 − 2 + 8."),("5 N sağa","Farkı doğru bulur ama yönü ilk girilen kuvvete göre yazar.")],
 "Denemelerden iki kural çıkar: aynı yönlü kuvvetler toplanır, zıt yönlü kuvvetler çıkarılır ve sonuç büyük olanın yönündedir. Yeni girişte sola 2 + 8 = 10 N, sağa 5 N vardır. Fark 5 N'dur ve büyük toplam sola olduğu için ekranda 5 N sola görünür.","P46","Programın kuralı yalnız tablodaki denemelerden çıkarılır."),
q("neden_sonuc","KG17","uzun şıklı","zor","Üç çocuk, bir kum çuvalını aynı doğrultuda iplerle çekiyor. Çocuklardan biri ipini bırakınca çuvala etki eden bileşke kuvvetin yönü değişmiyor ama büyüklüğü artıyor. Öteki iki çocuk kuvvetlerini hiç değiştirmiyor.\n\n**Bu sonucun açıklaması hangisidir?**",
 ["Bırakılan ipteki kuvvet, bileşke kuvvetin tersi yöndeydi; kalkınca karşı koyan etki azaldı.",("Bırakılan ipteki kuvvet, bileşke kuvvetle aynı yöndeydi; kalkınca öteki ipler güçlendi.","Aynı yönlü bir kuvvet kalkarsa bileşke artmaz, azalır; öteki kuvvetler de değişmemiştir."),("Bırakılan ipteki kuvvet, üç kuvvetin en küçüğüydü; küçük kuvvetler bileşkeyi etkilemez.","Küçük kuvvetin etkisiz olduğunu sanır; etkisiz olsaydı bileşke değişmezdi."),("Bırakılan ipteki kuvvet, üç kuvvetin en büyüğüydü; büyük kuvvet kalkınca bileşke artar.","Karşı yöndeki en büyük kuvvetin bileşkenin yönünü değiştirebileceğini düşünmez; belirleyici olan yöndür.")],
 "Zıt yönlü bir kuvvet bileşkeden çıkarılır; bu kuvvet kalkınca çıkarılan miktar azalır ve bileşke büyür. Örneğin sağa 30 N ve 20 N, sola 15 N varken bileşke 35 N'dur; sola çeken bırakınca 50 N olur. Aynı yönlü bir kuvvet kalksaydı bileşke küçülürdü."),
q("karsilastirma","KG2","görselli","kolay","Umut, oyuncak trenine üç farklı biçimde kuvvet uyguluyor. Kuvvetlerin yönlerini ve uygulama noktalarını karşılaştırmak istiyor.\n\n**Hangi iki durumda kuvvetlerin yönü aynı, uygulama noktası farklıdır?**",
 ["1 ve 2",("2 ve 3","İkisinde de el lokomotifin önündedir; uygulama yeri aynı, yönler zıttır."),("1 ve 3","İkisinde de parmakla itildiği için yönleri aynı sanır; biri sağa, öteki sola iter."),("Yalnız 3","Tek durumla karşılaştırma yapılamayacağını gözden kaçırır, sola itmeyi farklı nokta sanır.")],
 "1. durumda parmak son vagonu arkadan sağa iter. 2. durumda el lokomotifin önündeki kancayı sağa çeker. İki kuvvet de sağa doğrudur ama biri trenin arkasına, öteki önüne uygulanır. 3. durumda kuvvet trenin önüne uygulanır, yönü soladır.","P48","Elin değdiği yer ve ittiği yön yalnız görselde bulunur."),
q("surec_siralama","KG17","görselli","kolay","Zeynep, ikiden çok kuvvetin bileşkesini bulma yolunu dört karta yazıyor. Kartlar yere düşünce sıraları karışıyor.\n\n**Kartların doğru sırası hangisidir?**",
 ["L - N - K - M",("L - K - N - M","Grupların toplamı bulunmadan fark alınamayacağını gözden kaçırır."),("N - L - K - M","Kuvvetler yönlerine göre ayrılmadan her grup kendi içinde toplanamaz."),("L - N - M - K","Büyük toplam görülünce yönün yazılabileceğini düşünür; bileşke, fark alındıktan sonra yazılır.")],
 "Önce kuvvetler yönlerine göre ayrılır (L). Sonra her yöndeki kuvvetler kendi içinde toplanır (N). Büyük toplamdan küçük toplam çıkarılınca bileşkenin büyüklüğü bulunur (K). Son olarak bu bileşkeye büyük toplamın yönü yazılır (M).","P49","Adımlar yalnız kartlarda yazar."),
q("olumsuz_kok","KG5","görselli","zor","Üç balıkçı, bir kayığı kumsaldan denize götürmeye çalışıyor. Her biri kayığa aynı doğrultuda 100 N büyüklüğünde kuvvet uyguluyor.\n\n**Aşağıdaki değişikliklerden hangisi kayığa etki eden bileşke kuvveti <u>değiştirmez</u>?**",
 ["Kırmızı şapkalının ipi bırakıp yeşil şapkalının yanında sağa itmesi",("Yeşil şapkalının kayığın sağ ucuna geçip kayığı sola itmesi","İtmenin sürdüğüne bakar; yön değiştiği için bileşke 300 N'dan 100 N'a iner."),("Mavi şapkalının ipi bırakıp öteki ikisini kenardan izlemesi","Kayığın yine sağa gideceğine bakar; bileşke 300 N'dan 200 N'a iner."),("Dördüncü bir balıkçının yeşil şapkalının yanında sağa itmesi","Yönün aynı kalmasını yeterli sayar; bileşke 400 N'a çıkar.")],
 "Üç balıkçının kuvveti de sağa doğrudur, bileşke 300 N'dur. Kırmızı şapkalı çekmek yerine arkadan sağa iterse uygulama noktası değişir ama kuvvetin yönü ve büyüklüğü aynı kalır; bileşke yine 300 N olur. Öteki değişiklikler yönü ya da kuvvet sayısını değiştirir.","P50","Balıkçıların hangi yöne kuvvet uyguladığı görselden belirlenir."),
]

O=[
oy("hesapla_acikla","kolay","Bir tiyatro ekibi, gösteri öncesinde tekerlekli dekoru sahnenin sağına taşıyor. 3. görevli, dekorun çok hızlı gitmesini önlemek için onu karşıdan itiyor.",
 [("**Dekora etki eden bileşke kuvvetin büyüklüğünü ve yönünü bulunuz.**","Sağa: 65 + 55 = 120 N. Sola: 30 N. Bileşke 120 − 30 = 90 N, sağa.",3,"Yalnız sağa toplamı (120 N) bulan cevap 1 puan; 90 N'u bulup yönü yazmayan cevap 2 puan."),
  ("**3. görevlinin itmeyi bırakması durumunda bileşke kuvvetin nasıl değişeceğini nedeniyle açıklayınız.**","30 N artar ve 120 N olur; çünkü zıt yönlü kuvvet kalkınca toplamdan bir şey çıkarılmaz. Yön yine sağadır.",3,"Yalnız 'artar' yazan cevap 1 puan; 120 N'u bulup zıt yönlü kuvvetin kalktığını belirtmeyen cevap 2 puan.")],"P51"),
oy("siniflandir","orta","Bir geri dönüşüm tesisinde üç araç, aynı doğrultudaki halatlarla çekiliyor. Görevli, araçlara etki eden kuvvetleri tabloya yazıyor.",
 [("**Her aracın bileşke kuvvetini büyüklüğü ve yönüyle birlikte yazınız.**","1. araç: 75 − 60 = 15 N doğu. 2. araç: 40 − 25 = 15 N batı. 3. araç: 50 − 35 = 15 N doğu.",3,"Büyüklüğü ve yönü doğru yazılan her araç 1 puan; yönü yazılmayan araca puan verilmez."),
  ("**Bileşke kuvveti hem büyüklük hem yön bakımından aynı olan araçları belirleyiniz.**","1. ve 3. araç; ikisinin de bileşkesi 15 N ve doğuya doğrudur. 2. aracınki batıya doğrudur.",2,"Üç aracın da aynı olduğunu yalnız 15 N değerine bakarak yazan cevap 1 puan.")],"P52"),
oy("ciz_donustur","orta","Emir, bir cisme etki eden üç kuvveti ölçekli olarak kareli kâğıda çiziyor. Kâğıdın altına ölçeği de yazıyor.",
 [("**Üç kuvvetin büyüklüklerini ölçeği kullanarak newton cinsinden hesaplayınız.**","1. kuvvet 6 × 4 = 24 N, 2. kuvvet 3 × 4 = 12 N, 3. kuvvet 1 × 4 = 4 N.",3,"Her doğru büyüklük 1 puan; yalnız kare sayılarını (6, 3, 1) yazan cevap toplam 1 puan."),
  ("**Bileşke kuvveti aynı ölçekle bir okla çiziniz.**","Sağa 6 kare, sola 3 + 1 = 4 kare; fark 2 kare. Sağa doğru 2 kare uzunluğunda (8 N) bir ok çizilir.",3,"2 kare uzunluğunda ama sola çizilen ok 1 puan; sağa çizilip uzunluğu 6 ya da 10 kare olan ok 1 puan; 8 N yazıp ok çizmeyen cevap 2 puan.")],"P53"),
oy("iddia_sina","orta","Fen dersinde iki öğrenci, aynı doğrultudaki 12 N ve 5 N büyüklüğündeki iki kuvveti tartışıyor.\nPelin: \"Bileşke kesinlikle 17 N'dur.\"\nKoray: \"Bileşke 7 N de olabilir, yönler söylenmemiş.\"",
 [("**Hangi öğrencinin görüşünün doğru olduğunu iki durumu hesaplayarak gösteriniz.**","Koray doğrudur. Kuvvetler aynı yönlüyse 12 + 5 = 17 N, zıt yönlüyse 12 − 5 = 7 N olur.",4,"Koray'ı seçip yalnız 7 N'u gösteren cevap 2 puan; iki değeri de bulup öğrenci seçmeyen cevap 3 puan."),
  ("**Pelin'in cümlesini doğru olacak biçimde yeniden yazınız.**","Örnek: 'Kuvvetler aynı yönlüyse bileşke 17 N'dur.' Koşulu belirten her doğru cümle kabul edilir.",2,"Yalnız '17 N olabilir' yazıp aynı yön koşulunu belirtmeyen cevap 1 puan.")]),
oy("hatayi_duzelt","orta","Kerim, bir cisme etki eden bileşke kuvveti bulmak için aşağıdaki çözümü yapıyor. Çözümünde birden çok hata vardır.",
 [("**Kerim'in çözümündeki iki hatayı belirleyiniz.**","1) Zıt yönlü toplamları çıkarmak yerine toplamıştır (24 + 18). 2) Yönü kuvvet sayısına göre seçmiştir; yön, toplamı büyük olan tarafa göre belirlenir.",4,"Her doğru hata 2 puan; hatanın yalnız satırını gösterip nedenini yazmayan cevap 1'er puan."),
  ("**Doğru bileşke kuvveti büyüklüğü ve yönüyle hesaplayınız.**","24 − 18 = 6 N, sağa.",2,"6 N'u bulup yönü sola yazan ya da yazmayan cevap 1 puan.")],"P55"),
oy("deney_tasarla","zor","Aynı yönlü kuvvetlerin toplandığını, zıt yönlü kuvvetlerin çıkarıldığını sınıfta göstermek isteyen bir grup, masadaki malzemeleri kullanacaktır.",
 [("**Aynı yönlü iki kuvvetin bileşkesini gösterecek bir düzeneği çizerek anlatınız.**","İki dinamometre halkanın aynı yanına takılır ve aynı yöne çekilir. Halkanın öbür yanı iple tutulur. İki dinamometrenin değerleri yazılır ve toplanır; aynı çekiş tek dinamometreyle yapılınca bu toplam okunur.",4,"İki dinamometreyi aynı yana takan ama değerlerin nasıl karşılaştırılacağını yazmayan cevap 2 puan; yalnız malzeme adı yazan cevap 1 puan."),
  ("**Düzenekte hangi değişikliğin zıt yönlü kuvvetleri göstereceğini açıklayınız.**","Dinamometrelerden biri halkanın karşı yanına takılıp ters yöne çekilir; bu durumda değerler çıkarılır ve bileşke büyük değerin yönünde olur.",3,"Yalnız 'ters yöne çekilir' yazan cevap 2 puan; dinamometreyi değiştirip yönü belirtmeyen cevap 1 puan.")],"P56"),
oy("grafik_oku_karsilastir","orta","Bir liman görevlisi, kıyıya bağlı tekneye etki eden kuvvetleri sabah boyunca kaydediyor. İp tekneyi kıyıya, akıntı ise açığa doğru çekiyor.",
 [("**Bileşke kuvvetin en büyük olduğu saati ve bu andaki değerini grafikten bulunuz.**","9.10'da; 150 − 100 = 50 N, kıyıya doğru. (9.00'da 40 N, 9.20'de 0, 9.30'da 20 N'dur.)",3,"Saati doğru yazıp değeri 150 N ya da 250 N bulan cevap 1 puan; saatlerin farklarını doğru hesaplayıp en büyüğünü yanlış seçen cevap 2 puan."),
  ("**Bileşke kuvvetin hangi saatte açığa doğru olduğunu nedeniyle açıklayınız.**","9.30'da açığa doğrudur; çünkü bu saatte akıntının kuvveti (110 N) ipin kuvvetinden (90 N) büyüktür.",3,"Yalnız 9.30 yazan cevap 1 puan; iki kuvveti karşılaştırıp yönü yazmayan cevap 2 puan.")],"P57"),
oy("tahmin_et_uygula","orta","Bir baba, telefon kulübesi biçimindeki dolabı 90 N büyüklüğünde kuvvetle sağa itiyor. Oğlu iki durumda da dolaba 30 N büyüklüğünde kuvvet uyguluyor. Kuvvetler aynı doğrultudadır.",
 [("**İki durumdaki bileşke kuvvetleri ayrı ayrı hesaplayınız.**","1. durum: 90 − 30 = 60 N sağa. 2. durum: 90 + 30 = 120 N sağa.",4,"Her doğru durum 2 puan; büyüklüğü doğru, yönü eksik olan durum 1 puan."),
  ("**Oğlun kuvveti aynı kaldığı hâlde bileşkenin iki katına çıkmasının nedenini açıklayınız.**","Kuvvetin büyüklüğü değişmemiş, yönü değişmiştir. Zıt yönlüyken çıkarılan 30 N, aynı yönlü olunca eklenmiştir.",2,"Yalnız 'yer değiştirdi' yazıp kuvvetin yönünden söz etmeyen cevap 1 puan.")],"P58"),
oy("model_kur","zor","Işıl, bir oyuncak arabaya etki eden iki kuvveti çizmiştir. Görme engelli arkadaşının da anlayabilmesi için bu durumu ip, çubuk ve düğme gibi dokunulabilir malzemelerle modellemek istiyor.",
 [("**Çizimdeki iki kuvveti dokunarak anlaşılacak bir modelle gösteriniz.**","Örnek: Araba yerine kutu; sağa 8 cm, sola 5 cm uzunluğunda çubuk yapıştırılır, uçlarına yön için düğme konur. 1 cm 1 N'u gösterir. Uzunluk büyüklüğü, düğmeli uç yönü anlatır.",4,"Yönü gösterip uzunlukları 8 ve 5 ile orantılı seçmeyen model 2 puan; yalnız uzunluğu gösteren model 2 puan; ölçeği yazmayan ama orantılı model 3 puan."),
  ("**Modele bileşke kuvvetin nasıl ekleneceğini açıklayınız.**","Sağa doğru 8 − 5 = 3 cm uzunluğunda, farklı dokuda bir çubuk eklenir; 3 N sağa bileşkeyi gösterir.",3,"3 N'u bulup modelde nasıl gösterileceğini yazmayan cevap 2 puan; çubuğu sağa koyup uzunluğunu yanlış alan cevap 1 puan.")],"P59"),
oy("karsilastir","orta","Bir taşıma işçisi, aynı varile üç farklı zamanda kuvvet uyguluyor. Kuvvetlerin büyüklükleri resimlerin altında yazılıdır.",
 [("**1. ve 2. kuvvetin bir ortak, bir farklı özelliğini yazınız.**","Ortak: büyüklükleri (200 N). Farklı: doğrultuları; 1 düşey, 2 yataydır. (Yönlerinin farklı olduğu da kabul edilir.)",2,"Ortak özellik 1 puan, farklı özellik 1 puan; yalnız 'biri çekme' yazan cevap farklı özellik için puan almaz."),
  ("**2. ve 3. kuvvetin aynı anda aynı varile uygulandığını düşünerek bileşke kuvveti hesaplayınız.**","İkisi de yatay ve sağa doğrudur: 200 + 150 = 350 N, sağa.",3,"İten ile çekeni zıt yönlü sayıp 50 N bulan cevap 1 puan; 350 N'u bulup yönü yazmayan cevap 2 puan.")],"P60"),
oy("eksik_veri_bul","zor","Laboratuvarda bir halka, iki yanından dinamometrelerle çekiliyor. Son denemede soldaki dinamometrenin değeri okunmadan düzenek toplanmıştır.",
 [("**İlk iki denemeden bileşke kuvvetin nasıl bulunduğuna ilişkin kuralı çıkarınız.**","Zıt yönlü kuvvetlerde büyük değerden küçük değer çıkarılır; bileşke büyük kuvvetin yönündedir.",3,"Yalnız 'çıkarılır' yazan cevap 1 puan; işlemi ve yönü birlikte yazmayan, yalnız örnek sayı veren cevap 2 puan."),
  ("**Okunmayan değeri bu kuralı kullanarak hesaplayınız.**","Bileşke 4 N sağa olduğundan soldaki değer 9 − 4 = 5 N'dur.",2,"9 + 4 = 13 N bulan cevap, bileşkenin sola olacağını gözden kaçırdığı için 1 puan.")],"P61"),
oy("belge_incele","zor","Yerel bir gazetede şu haber yer alıyor: \"Çamura saplanan ambulansı 6 kişi arkadan itti, bir traktör önden çekti. Kişilerin her biri 150 N, traktör 1200 N kuvvet uyguladı. Ambulansı geri çeken kuvvet 1900 N olarak ölçüldü.\"",
 [("**Ambulansı ileri götürmeye çalışan toplam kuvveti hesaplayınız.**","6 × 150 = 900 N; 900 + 1200 = 2100 N, ileri.",3,"900 N'u bulup traktörü eklemeyen cevap 2 puan; 150 + 1200 = 1350 N yazan cevap 1 puan."),
  ("**Bileşke kuvveti bularak kaç kişi bırakırsa ambulansı ileri götüren bir bileşke kalmayacağını belirleyiniz.**","Bileşke 2100 − 1900 = 200 N, ileri. Bir kişi bırakırsa 50 N ileri kalır; iki kişi bırakırsa ileri toplam 1800 N olur ve 1900 N'dan küçük kalır. Cevap 2 kişi.",4,"Yalnız 200 N bileşkeyi bulan cevap 2 puan; '1 kişi' yazıp işlemini gösteren cevap 3 puan.")]),
oy("gorsel_acikla","orta","Büyük bir gemiyi limandan çıkarmak için üç römorkör görevlendiriliyor. Kaptan, gemiye o anda hangi römorkörlerin kuvvet uyguladığını anlamaya çalışıyor.",
 [("**Gemiye kuvvet uygulayan römorkörleri görselden iki ipucu göstererek belirleyiniz.**","Turuncu römorkörün halatı gergindir, gemiyi sağa çeker. Yeşil römorkör gemiye değer ve sağa iter. Sarının halatı gevşektir, kuvvet uygulamaz.",3,"İki römorkörü ipucu göstermeden yazan cevap 1 puan; bir römorkörü ipucuyla yazan cevap 2 puan."),
  ("**Bu iki kuvvetin toplanması mı, çıkarılması mı gerektiğini nedeniyle açıklayınız.**","Toplanır; biri itse biri çekse de ikisi de gemiyi sağa götürür, kuvvetler aynı yönlüdür.",3,"'Toplanır' yazıp yön gerekçesi vermeyen cevap 1 puan; 'aynı yönde' deyip işlemi yazmayan cevap 2 puan.")],"P63"),
oy("kurallara_gore_tasarla","zor","Bir masa oyununda oyuncular, bir pulu hareket ettirmek için kuvvet kartları seçiyor. Seçilen kartlardaki kuvvetler pula aynı anda ve aynı doğrultuda uygulanır.",
 [("**Bileşkesi 2 N ve sağa olan üç kartı işlemini göstererek seçiniz.**","1, 2 ve 4. kartlar: 5 + 6 − 9 = 2 N, sağa.",3,"İki kartla 6 − 4 = 2 N kurup üçüncü kartı eklemeyen cevap 1 puan; doğru kartları yazıp işlemi göstermeyen cevap 2 puan."),
  ("**Üç kartla elde edilebilecek en büyük bileşkeyi yönüyle belirleyiniz.**","2, 5 ve 6. kartlar: 9 + 2 + 4 = 15 N, sola. Sağa olan üç kart 5 + 3 + 6 = 14 N verir; 15 N daha büyüktür.",3,"Yalnız sağa olan kartları deneyip 14 N bulan cevap 1 puan; 15 N'u bulup yönü yazmayan cevap 2 puan.")],"P64"),
oy("cozum_tasarla","zor","Okul bahçesindeki tekerlekli basket potasının sağa, boş alana taşınması gerekiyor. Dört öğrencinin her biri en çok 80 N büyüklüğünde yatay kuvvet uygulayabiliyor. Potayı kaydırmak için en az 300 N'luk bir bileşke kuvvet gerekiyor.",
 [("**Görseldeki koşulları dikkate alarak öğrencilerin potayı nasıl hareket ettirebileceğini planlayınız.**","Solda duvar olduğu için arkadan itilemez. Dört öğrenci de sağda durup ipi sağa doğru, yatay ve birlikte çeker.",3,"İpi çekmeyi yazıp yönü ya da kaç kişinin çekeceğini belirtmeyen cevap 2 puan; soldan itmeyi öneren cevap, duvarı gözden kaçırdığı için 1 puan."),
  ("**Planınızın yeterli olup olmadığını hesapla gösteriniz.**","4 × 80 = 320 N; 320 N, 300 N'dan büyüktür, plan yeterlidir.",2,"320 N'u bulup 300 N ile karşılaştırmayan cevap 1 puan.")],"P65"),
]
