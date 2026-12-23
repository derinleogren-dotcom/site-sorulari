KOD="F.8.2.2.3"; AD="Akraba evliliklerinin genetik sonuçlarını tartışır."
from ciz import *
def tablo(baslik,satir,gen=(5.4,2.2),renk=None,fs=9):
    """Çok satırlı (\\n içeren) hücrelerde satır yüksekliğini büyüten tablo."""
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs); t.auto_set_column_width(list(range(len(baslik)))); t.scale(1,1.6)
        satirlar=[baslik]+[list(r) for r in satir]
        for (i,j),c in t.get_celld().items():
            n=max(str(x).count("\n")+1 for x in satirlar[i])
            if n>1: c.set_height(c.get_height()*(0.62*n+.15))
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
# ---------------------------------------------------------------- genetik çizim yardımcıları (yalnız bu kazanım)
import textwrap
import matplotlib.patches as mp
RN={"sarı":"#f4d03f","yeşil":"#7cb342","mor":"#8e44ad","beyaz":"#ffffff","pembe":"#f48fb1","kırmızı":"#e53935"}
def _kt(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",z=3,**k):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=z,**k)
def _ok(ax,a,b,et=None,fs=8,c="#444",dy=0,dx=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2+dx,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)
def tohum(ax,x,y,r=.28,renk="sarı",bur=False,z=4):
    th=np.linspace(0,2*np.pi,90); rr=r*(1+(.09*np.sin(9*th) if bur else 0))
    ax.add_patch(mp.Polygon(np.c_[x+rr*np.cos(th),y+rr*np.sin(th)],fc=RN.get(renk,renk),ec="#4e4e2a",lw=1,zorder=z))
    if not bur: ax.add_patch(mp.Circle((x-.3*r,y+.3*r),.18*r,fc="white",ec="none",alpha=.6,zorder=z+1))
    else:
        for a in (0.6,2.2,4.0): ax.plot([x,x+.6*r*np.cos(a)],[y,y+.6*r*np.sin(a)],c="#4e4e2a",lw=.7,zorder=z+1)
def cicek(ax,x,y,r=.32,renk="mor",z=4):
    for i in range(5):
        a=np.pi/2+2*np.pi*i/5
        ax.add_patch(mp.Ellipse((x+.55*r*np.cos(a),y+.55*r*np.sin(a)),r*.9,r*.62,angle=np.degrees(a),fc=RN.get(renk,renk),ec="#444",lw=.9,zorder=z))
    ax.add_patch(mp.Circle((x,y),r*.22,fc="#f9e79f",ec="#444",lw=.8,zorder=z+1))
def bitki(ax,x,boy=2.0,renk="mor",y0=0,cicek_var=True):
    ax.plot([x,x],[y0,y0+boy],c="#2e7d32",lw=2.2,zorder=3)
    for i,h in enumerate(np.linspace(.35,boy-.35,max(2,int(boy/0.55)))):
        sgn=1 if i%2 else -1
        ax.add_patch(mp.Ellipse((x+sgn*.22,y0+h),.42,.2,angle=sgn*25,fc="#81c784",ec="#2e7d32",lw=.8,zorder=3))
    if cicek_var: cicek(ax,x,y0+boy+.12,renk=renk)
def bakla(ax,x,y,tohumlar,boy=None,acik=True,renk="#9ccc65"):
    """Açık bakla: tohumlar = [(renk,bur), ...] soldan sağa."""
    n=len(tohumlar); L=boy or (.62*n+.5)
    ax.add_patch(mp.FancyBboxPatch((x,y-.32),L,.64,boxstyle="round,pad=.02,rounding_size=.32",fc=renk,ec="#33691e",lw=1.3,zorder=2))
    ax.add_patch(mp.FancyBboxPatch((x+.12,y-.2),L-.24,.4,boxstyle="round,pad=.02,rounding_size=.2",fc="#f1f8e9",ec="#558b2f",lw=.8,zorder=3))
    for i,(c,b) in enumerate(tohumlar): tohum(ax,x+.25+.31+i*(L-.5)/n,y,.24,c,b,z=5)
def kart(ax,x,y,w,h,baslik,satir,fc="#fffde7",ec="#8d6e63",fs=9,bfs=10):
    ax.add_patch(mp.FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.04,rounding_size=.15",fc=fc,ec=ec,lw=1.4,zorder=1))
    ax.text(x+w/2,y+h-.25,baslik,ha="center",va="top",fontsize=bfs,weight="bold",zorder=2)
    for i,s in enumerate(satir): ax.text(x+w/2,y+h-.75-i*.42,s,ha="center",va="top",fontsize=fs,zorder=2)
def kartlar(liste,w=2.3,h=2.0,gen=None,fs=9,ncol=None):
    """liste: (başlık, [satırlar]); ncol verilirse ızgara."""
    def f(ax):
        nc=ncol or len(liste); nr=(len(liste)+nc-1)//nc
        for i,(b,s_) in enumerate(liste):
            r,c=divmod(i,nc); kart(ax,c*(w+.3),(nr-1-r)*(h+.3),w,h,b,s_,fs=fs)
        ax.set_xlim(-.15,nc*(w+.3)-.15); ax.set_ylim(-.15,nr*(h+.3)-.15); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.55*(ncol or len(liste))+.4,6),1.9))
def punnett(ust,sol,hucre,baslik="",ust_et="",sol_et="",tohumlar=None,gen=(3.4,3.0),fs=12,vurgu=()):
    """2x2 (ya da 1x2/2x1) çaprazlama tablosu. hucre[i][j]: satır i, sütun j. tohumlar[i][j]: (renk,bur) ya da None."""
    def f(ax):
        nr,nc=len(sol),len(ust)
        for j,g in enumerate(ust):
            ax.add_patch(mp.Circle((j+1.5,nr+.5),.3,fc="#e3f2fd",ec="#1565c0",lw=1.3)); ax.text(j+1.5,nr+.5,g,ha="center",va="center",fontsize=fs,weight="bold")
        for i,g in enumerate(sol):
            ax.add_patch(mp.Circle((.5,nr-i-.5),.3,fc="#fce4ec",ec="#ad1457",lw=1.3)); ax.text(.5,nr-i-.5,g,ha="center",va="center",fontsize=fs,weight="bold")
        for i in range(nr):
            for j in range(nc):
                ax.add_patch(mp.Rectangle((j+1,nr-i-1),1,1,fc="#fff59d" if (i,j) in vurgu else "white",ec="#333",lw=1.3))
                t=hucre[i][j] if hucre else ""
                if tohumlar and tohumlar[i][j]:
                    tohum(ax,j+1.5,nr-i-.62,.2,*tohumlar[i][j]); ax.text(j+1.5,nr-i-.2,t,ha="center",va="center",fontsize=fs-2,weight="bold")
                else: ax.text(j+1.5,nr-i-.5,t,ha="center",va="center",fontsize=fs,weight="bold")
        if ust_et: ax.text(1+nc/2,nr+1.05,ust_et,ha="center",va="bottom",fontsize=9)
        if sol_et: ax.text(-.05,nr/2,sol_et,ha="right",va="center",fontsize=9,rotation=90)
        if baslik: ax.set_title(baslik,fontsize=9.5)
        ax.set_xlim(-.4 if sol_et else -.05,nc+1.1); ax.set_ylim(-.1,nr+1.45 if ust_et else nr+.95); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def kromozom(ax,x,y,tip="X",h=.9,c="#7e57c2",lw=7):
    a=h/2
    if tip=="X":
        ax.plot([x-a*.45,x+a*.45],[y-a,y+a],c=c,lw=lw,solid_capstyle="round",zorder=3)
        ax.plot([x-a*.45,x+a*.45],[y+a,y-a],c=c,lw=lw,solid_capstyle="round",zorder=3)
    else:
        ax.plot([x,x],[y-a,y+a*.15],c=c,lw=lw,solid_capstyle="round",zorder=3)
        ax.plot([x-a*.4,x],[y+a*.6,y+a*.15],c=c,lw=lw,solid_capstyle="round",zorder=3)
        ax.plot([x+a*.4,x],[y+a*.6,y+a*.15],c=c,lw=lw,solid_capstyle="round",zorder=3)
def agac(ifade,gen=(6,6.2)):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.1,12.6); ax.set_ylim(.0,8.0); ax.axis("off")
        X=[1.45,5.15,8.85]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kt(ax,X[lv],y,ifade[k],w=17,fs=9); k+=1
                hed=[(X[lv+1]-1.4,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.5,y+.42),(11.5,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.4,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.5,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(12.0,7.85,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,gen)
def sutun(ad,de,yl,renk=None,ylim=None,baslik="",gen=(5,3),xl=""):
    def f(ax):
        ax.bar(ad,de,color=renk or "#64b5f6",ec="#333")
        for i,v in enumerate(de): ax.text(i,v+max(de)*.02,f"{v:g}".replace(".",","),ha="center",va="bottom",fontsize=9)
        ax.set_ylabel(yl); ax.spines[["top","right"]].set_visible(False)
        if xl: ax.set_xlabel(xl)
        ax.set_ylim(0,ylim or max(de)*1.18)
        if baslik: ax.set_title(baslik,fontsize=9.5)
    return (f,gen)
def gruplu(kat,seriler,etik,yl,renk=("#f4d03f","#7cb342","#8e44ad","#bdbdbd"),ylim=None,baslik="",gen=(5.6,3)):
    def f(ax):
        n=len(seriler); w=.8/n; x=np.arange(len(kat))
        for k,(s,e) in enumerate(zip(seriler,etik)):
            ax.bar(x+(k-(n-1)/2)*w,s,w,label=e,color=renk[k],ec="#333")
            for i,v in enumerate(s): ax.text(x[i]+(k-(n-1)/2)*w,v+(ylim or max(max(s) for s in seriler)*1.2)*.015,f"{v:g}",ha="center",va="bottom",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9); ax.set_ylabel(yl); ax.legend(fontsize=9,frameon=False)
        ax.spines[["top","right"]].set_visible(False); ax.set_ylim(0,ylim or max(max(s) for s in seriler)*1.2)
        if baslik: ax.set_title(baslik,fontsize=9.5)
    return (f,gen)
def torbalar(t1,t2,et=("1. torba","2. torba"),gen=(5.4,2.6)):
    """t1,t2: [(renk, adet), ...]"""
    def f(ax):
        for k,(tt,e) in enumerate(zip((t1,t2),et)):
            x0=k*4.2
            ax.add_patch(mp.FancyBboxPatch((x0,0),3.4,2.4,boxstyle="round,pad=.05,rounding_size=.5",fc="#efebe9",ec="#6d4c41",lw=1.5))
            ax.plot([x0+1.2,x0+1.7,x0+2.2],[2.45,2.2,2.45],c="#6d4c41",lw=2)
            top=[c for c,a in tt for _ in range(a)]
            for i,c in enumerate(top):
                r,cc=divmod(i,6); ax.add_patch(mp.Circle((x0+.45+cc*.5,.4+r*.5),.2,fc=RN.get(c,c),ec="#333",lw=1))
            ax.text(x0+1.7,-.25,e,ha="center",va="top",fontsize=10,weight="bold")
        ax.set_xlim(-.2,7.8); ax.set_ylim(-.75,2.7); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def soyagaci(bireyler,ciftler,cocuklar,gen=(5.6,3.2),lejant=True,r=.32,fs=9,et_alt=None):
    """bireyler: {no: (x, y, 'E'/'K', 'S'/'T'/'H'/'?' , etiket)}  S sağlıklı, T taşıyıcı (yarı dolu), H hasta (dolu), '?' doğacak çocuk (kesik çizgi)
       ciftler: [(a, b, akraba_mi)]; cocuklar: [(cift_indeksi, [çocuk no'ları])]"""
    def sembol(ax,x,y,c,d,et):
        ls="--" if d=="?" else "-"
        if c=="E": P=mp.Rectangle((x-r,y-r),2*r,2*r,fc="white",ec="#333",lw=1.4,ls=ls,zorder=3)
        else: P=mp.Circle((x,y),r,fc="white",ec="#333",lw=1.4,ls=ls,zorder=3)
        ax.add_patch(P)
        if d=="H":
            if c=="E": ax.add_patch(mp.Rectangle((x-r,y-r),2*r,2*r,fc="#455a64",ec="#333",lw=1.4,zorder=4))
            else: ax.add_patch(mp.Circle((x,y),r,fc="#455a64",ec="#333",lw=1.4,zorder=4))
        if d=="T":
            if c=="E": ax.add_patch(mp.Rectangle((x-r,y-r),r,2*r,fc="#455a64",ec="none",zorder=4))
            else: ax.add_patch(mp.Wedge((x,y),r,90,270,fc="#455a64",ec="none",zorder=4))
            if c=="E": ax.add_patch(mp.Rectangle((x-r,y-r),2*r,2*r,fc="none",ec="#333",lw=1.4,zorder=5))
            else: ax.add_patch(mp.Circle((x,y),r,fc="none",ec="#333",lw=1.4,zorder=5))
        if d=="?": ax.text(x,y,"?",ha="center",va="center",fontsize=11,weight="bold",zorder=6)
        if et: ax.text(x,y-r-.08,et,ha="center",va="top",fontsize=fs,zorder=6)
    def f(ax):
        B=bireyler
        for a,b,ak in ciftler:
            (xa,ya),(xb,yb)=B[a][:2],B[b][:2]; x1,x2=sorted((xa,xb))
            if ak:
                ax.plot([x1+r,x2-r],[ya+.06,yb+.06],c="#333",lw=1.3); ax.plot([x1+r,x2-r],[ya-.06,yb-.06],c="#333",lw=1.3)
            else: ax.plot([x1+r,x2-r],[ya,yb],c="#333",lw=1.3)
        for ci,ch in cocuklar:
            a,b,_=ciftler[ci]; (xa,ya),(xb,yb)=B[a][:2],B[b][:2]; mx=(xa+xb)/2
            yc=B[ch[0]][1]; ym=(ya+yc)/2+.05
            ax.plot([mx,mx],[ya,ym],c="#333",lw=1.3)
            xs=[B[c][0] for c in ch]; ax.plot([min(xs+[mx]),max(xs+[mx])],[ym,ym],c="#333",lw=1.3)
            for c in ch: ax.plot([B[c][0],B[c][0]],[ym,B[c][1]+r],c="#333",lw=1.3,ls="--" if B[c][3]=="?" else "-")
        for n,(x,y,c,d,et) in B.items(): sembol(ax,x,y,c,d,et)
        xs=[v[0] for v in B.values()]; ys=[v[1] for v in B.values()]
        x0,x1=min(xs)-.6,max(xs)+.6
        if lejant:
            lx=x1+.3; items=[("E","S","Sağlıklı erkek"),("K","S","Sağlıklı kadın"),("E","T","Taşıyıcı"),("E","H","Hasta")]
            if lejant=="kisa": items=[("E","S","Erkek"),("K","S","Kadın"),("E","H","Hasta")]
            for i,(c,d,t) in enumerate(items):
                yy=max(ys)-i*.75; sembol(ax,lx+.3,yy,c,d,None); ax.text(lx+.8,yy,t,va="center",fontsize=fs)
            if any(ak for _,_,ak in ciftler):
                yy=max(ys)-len(items)*.75; ax.plot([lx,lx+.6],[yy+.06,yy+.06],c="#333",lw=1.3); ax.plot([lx,lx+.6],[yy-.06,yy-.06],c="#333",lw=1.3)
                ax.text(lx+.8,yy,"Akraba evliliği",va="center",fontsize=fs)
            x1=lx+3.3
        ax.set_xlim(x0,x1); ax.set_ylim(min(ys)-.85,max(ys)+.55); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def cizgi_g(x,ys,etik,xl,yl,stil=("-o","-s"),ylim=None,gen=(5.4,3),renk=("#c62828","#1565c0"),iki_eksen=False):
    def f(ax):
        if iki_eksen:
            ax.plot(x,ys[0],stil[0],c=renk[0],label=etik[0]); ax.set_ylabel(etik[0],color=renk[0])
            a2=ax.twinx(); a2.plot(x,ys[1],stil[1],c=renk[1],label=etik[1]); a2.set_ylabel(etik[1],color=renk[1])
            a2.spines[["top"]].set_visible(False); a2.set_ylim(0,max(ys[1])*1.25); ax.set_ylim(0,max(ys[0])*1.25)
        else:
            for y,e,s_,c in zip(ys,etik,stil,renk): ax.plot(x,y,s_,c=c,label=e)
            ax.legend(fontsize=9,frameon=False); ax.set_ylabel(yl)
            if ylim: ax.set_ylim(*ylim)
        ax.set_xticks(x); ax.set_xlabel(xl); ax.grid(alpha=.3); ax.spines[["top"]].set_visible(False)
        if not iki_eksen: ax.spines[["right"]].set_visible(False)
    return (f,gen)
def gen_kromozom(ciftler,gen=(5.6,2.4)):
    """ciftler: [(etiket, gen1, gen2)] — her kişi için bir kromozom çifti; a geni kırmızı bantla."""
    def f(ax):
        for i,(et,g1,g2) in enumerate(ciftler):
            x0=i*2.2
            for k,gg in enumerate((g1,g2)):
                x=x0+.5+k*.7
                ax.add_patch(mp.FancyBboxPatch((x-.15,0),.3,2.2,boxstyle="round,pad=.02,rounding_size=.15",fc="#d1c4e9",ec="#4527a0",lw=1.2))
                ax.add_patch(mp.Rectangle((x-.15,1.25),.3,.22,fc="#c62828" if gg=="a" else "#43a047",ec="#333",lw=.8))
                ax.text(x+.25,1.36,gg,ha="left",va="center",fontsize=11,weight="bold")
            ax.text(x0+.85,-.2,et,ha="center",va="top",fontsize=9.5,weight="bold")
        ax.set_xlim(-.2,len(ciftler)*2.2); ax.set_ylim(-.75,2.4); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
CIZ={}; GEM={}; T=[]; O=[]
def t(**k): T.append(k)
def o(**k): O.append(k)

# ===================== TEST =====================
# 1
CIZ["P01"]=soyagaci({1:(0,4,"E","S","Hasan"),2:(1.4,4,"K","S","Fatma"),3:(4.2,4,"E","S","Ali"),4:(5.6,4,"K","S","Ayşe"),
    5:(-1.6,2,"E","S","Cem"),6:(-.2,2,"K","S","Pınar"),7:(1.6,2,"E","S","Kemal"),8:(3.0,2,"K","S","Sevgi"),9:(4.8,2,"E","S","Murat"),10:(6.2,2,"K","S","Leyla"),
    11:(-.9,0,"E","S","Efe"),12:(2.3,0,"K","S","Nazlı"),13:(5.5,0,"E","S","Kerem")},
    [(1,2,False),(3,4,False),(5,6,False),(7,8,False),(9,10,False)],[(0,[6,7]),(1,[8,9]),(2,[11]),(3,[12]),(4,[13])],lejant=False,gen=(6,3.0))
t(tip="karsilastirma",kalip="görselli",z="kolay",g="P01",kurgu="KG7",islev="Öğrenci aile bireylerinin kimin çocuğu olduğunu yalnız görselden alır.",
k="Kerem, sosyal bilgiler ödevi için üç kuşaktan oluşan aile şemasını çiziyor. Şemada evli çiftler yatay çizgiyle bağlanmış, çocuklar anne ve babalarının altına yerleştirilmiştir. Kerem, şemaya bakarak şu ikilileri not ediyor:\n\nI. Nazlı ile Kerem\nII. Nazlı ile Efe\nIII. Efe ile Kerem'in ileride doğacak kız kardeşi\n\n**Kerem'in aile şemasına göre hangi ikililerin ileride yapacağı evlilik akraba evliliği olur?**",
s=ONC,sira=True,dogru="I ve II",
cel=["Efe'nin annesi Pınar ile Nazlı'nın babası Kemal kardeştir; Nazlı ile Efe de kuzendir.",None,
     "Kerem'in ailesi ile Efe'nin ailesinin ortak atası yoktur; ikisi yalnız Nazlı'nın kuzenidir.",
     "Kerem'in babası Murat ile Nazlı'nın annesi Sevgi kardeştir; I. ikili de kuzendir."],
coz="Akraba evliliği, aralarında kan bağı olan kişilerin evlenmesidir. Şemada Nazlı'nın annesi Sevgi ile Kerem'in babası Murat, Ali ve Ayşe'nin çocuklarıdır; Nazlı ile Kerem kuzendir (I). Nazlı'nın babası Kemal ile Efe'nin annesi Pınar da Hasan ve Fatma'nın çocuklarıdır; Nazlı ile Efe de kuzendir (II). Kerem'in kız kardeşi ile Efe'nin ise ortak dede ya da ninesi yoktur (III). Ortak bir kuzene sahip olmak iki kişiyi kan bağıyla akraba yapmaz.")
# 2
CIZ["P02"]=gen_kromozom([("Dede","A","a"),("1. kuzen","A","a"),("2. kuzen","A","a"),("Selma Hanım","A","A")])
t(tip="neden_sonuc",kalip="görselli",z="orta",g="P02",
k="Genetik danışmanlık merkezindeki modelde bir dedenin, iki torununun (kuzenlerin) ve aileyle akrabalığı olmayan Selma Hanım'ın bir hastalıkla ilgili genleri kromozom çiftleri üzerinde gösteriliyor. Hastalık çekinik genle (a) aktarılır; A sağlıklı gendir.\n\n**Modele göre iki kuzenin birbiriyle evlenmesi, kuzenlerden birinin Selma Hanım'la evlenmesine göre neden daha risklidir?**",
s=["İki kuzen de dededen gelen a genini taşıdığı için çocuklarına birer a geni aktarabilir; Selma Hanım a taşımadığından onunla evlilikte aa çocuk oluşmaz.",
   "Kuzenler aynı aileden geldiği için evlendiklerinde A genleri a genine dönüşür.",
   "Kuzenlerin çocuklarında A geni bulunamaz; Selma Hanım'ın çocuklarında ise yalnız A bulunur.",
   "Selma Hanım'ın genleri kuzenlerinkinden baskın olduğu için onun çocuklarında hastalık genleri yok olur."],
cel=[None,"Evlilik genlerin yapısını değiştirmez; risk, iki eşin de zaten a taşımasından kaynaklanır.",
     "Kuzenler Aa olduğundan çocuklarının çoğu A geni taşır; yalnız bir kısmı aa olabilir.",
     "Selma Hanım'la evlilikte kuzenin a geni çocuklara geçebilir; çocuk taşıyıcı olabilir ama hasta olmaz. Gen yok olmaz."],
coz="Modelde dedenin bir kromozomunda a geni vardır ve bu gen iki torununa da geçmiştir; iki kuzen de Aa'dır. İki kuzen evlenirse her çocuğun iki eşten de a alma, yani aa olma olasılığı 1/4'tür. Selma Hanım AA olduğu için onunla yapılan evlilikte çocuklar en fazla taşıyıcı (Aa) olur, hasta olmaz. D seçeneği, baskın genin çekinik geni yok ettiğini sanan yanılgıya dayanır.")
# 3
CIZ["P03"]=sutun(["Akraba\ndeğil","İkinci dereceden\nkuzen","Birinci dereceden\nkuzen"],[2,4,9],"Hasta doğan bebek\n(her 1000 doğumda)",renk=["#90caf9","#ffcc80","#ef9a9a"],gen=(5,3.1))
t(tip="veri_yorumlama",kalip="grafikli",z="orta",g="P03",
k="Bir sağlık müdürlüğü, ebeveynlerinin akrabalık durumuna göre bebeklerde çekinik genle aktarılan kalıtsal hastalıkların görülme sıklığını temsilî verilerle grafikte özetliyor.\n\n**Grafikteki temsilî verilere göre aşağıdaki yargılardan hangisine ulaşılabilir?**",
s=["Ebeveynler arasındaki akrabalık yakınlaştıkça bebeklerde çekinik kalıtsal hastalık görülme sıklığı artar.",
   "Ebeveynleri akraba olmayan bebeklerde çekinik kalıtsal hastalık görülmez.",
   "Birinci dereceden kuzenlerin bebeklerinin çoğunda çekinik kalıtsal hastalık görülür.",
   "Akraba evliliği, çekinik hastalık genlerinin yeni oluşmasına neden olur."],
cel=[None,"Grafikte akraba olmayan ebeveynlerin her 1000 bebeğinden 2'sinde hastalık görülmektedir; sıklık sıfır değildir.",
     "Her 1000 bebekten 9'u, bebeklerin çoğu değil, yüzde birinden azıdır.",
     "Grafik hastalık sıklığını gösterir; genlerin nasıl oluştuğuna dair bilgi vermez. Akraba evliliği yeni gen oluşturmaz."],
coz="Grafikte hasta doğan bebek sayısı akraba olmayan ebeveynlerde 1000'de 2, ikinci dereceden kuzenlerde 4, birinci dereceden kuzenlerde 9'dur; akrabalık yakınlaştıkça sıklık artmaktadır. Akraba olmayanlarda da hasta bebek bulunduğu için hastalığın yalnız akraba evliliğinde görüldüğü söylenemez. C seçeneği \"artış\" ile \"çoğunluk\" kavramlarını karıştıran öğrencinin tuzağıdır.")
# 4
CIZ["P04"]=soyagaci({1:(0,2,"E","S","1"),2:(1.6,2,"K","S","2"),3:(-.3,0,"K","S","3"),4:(.8,0,"E","H","4"),5:(1.9,0,"E","S","5")},
    [(1,2,False)],[(0,[3,4,5])],lejant="kisa",gen=(4.6,2.3))
t(tip="deney_yorumlama",kalip="görselli",z="kolay",g="P04",
k="Bir aile hekimi, çekinik bir genle aktarılan kalıtsal hastalık nedeniyle tedavi gören bir çocuğun ailesini soy ağacıyla kayda geçiriyor. Ailede başka hasta birey bulunmuyor.\n\n**Aile hekiminin soy ağacına göre 1 ve 2 numaralı bireyler için aşağıdakilerden hangisi kesinlikle doğrudur?**",
s=["İkisi de hastalık genini taşır ama hastalığı göstermez.","İkisi de hastalık geni bakımından AA genotiplidir.",
   "Yalnız 1 numaralı birey hastalık genini taşır.","İkisi de hastalığı gösterir ama belirtiler hafiftir."],
cel=[None,"AA genotipli iki ebeveynden aa genotipli çocuk oluşamaz.",
     "Çocuğun hasta olması için iki ebeveynden de birer hastalık geni alması gerekir.",
     "Soy ağacında 1 ve 2 numaralı bireylerin sembolleri boştur; bu bireyler hasta değildir."],
coz="Soy ağacında 4 numaralı çocuk hastadır; hastalık çekinik olduğuna göre bu çocuğun genotipi aa'dır. Çocuk bu genlerden birini anneden, birini babadan almıştır; bu yüzden 1 ve 2 numaralı bireylerin ikisi de a geni taşır. Ebeveynlerin sembolleri boş olduğundan hasta değildirler; yani ikisi de taşıyıcıdır (Aa). C seçeneği, hastalık geninin yalnız babadan gelebileceğini sanan öğrencinin seçimidir.")
# 5
CIZ["P05"]=soyagaci({1:(0,4,"E","T","1"),2:(1.5,4,"K","S","2"),3:(-.6,2,"K","S","3"),4:(.75,2,"E","T","4"),5:(2.1,2,"K","T","5"),6:(3.5,2,"E","S","6"),
   7:(.75,0,"E","T","7"),8:(2.1,0,"K","T","8"),9:(1.4,-2,"E","H","9")},
   [(1,2,False),(3,4,False),(5,6,False),(7,8,True)],[(0,[4,5]),(1,[7]),(2,[8]),(3,[9])],gen=(5.8,4.0))
t(tip="onculu",kalip="öncüllü",z="zor",g="P05",sira=True,dogru="I ve II",
k="Bir genetik danışmanı, çekinik bir hastalığın dört kuşak boyunca izlendiği ailenin soy ağacını hazırlıyor. Soy ağacında taşıyıcı olduğu testle belirlenen bireyler yarı dolu sembolle gösterilmiştir.\n\nI. 7 ve 8 numaralı bireyler birbirinin kuzenidir.\nII. 9 numaralı bireydeki hastalık genleri 1 numaralı bireyden gelmiş olabilir.\nIII. 3 numaralı birey hastalık genini taşır.\n\n**Danışmanın soy ağacına göre yukarıdakilerden hangileri doğrudur?**",
s=ONC,
cel=["II de doğrudur; 1 numaralı bireyin a geni 4 ve 5 aracılığıyla 7 ve 8'e, onlardan da 9'a geçebilir.",None,
    "III yanlıştır; 3 numaralı birey sağlıklı ve taşıyıcı değildir, 7'nin a geni babası 4'ten gelmiştir.",
    "I doğrudur; 7 ve 8'in ebeveynleri olan 4 ve 5 kardeştir."],
coz="4 ve 5 numaralı bireyler 1 ve 2'nin çocukları, yani kardeştir; bu kardeşlerin çocukları olan 7 ile 8 kuzendir (I doğru). Ailede ilk taşıyıcı 1 numaralı bireydir; a geni 4 ve 5'e, oradan 7 ve 8'e geçmiş, kuzenlerin evliliğinde 9 numaralı çocuk aa olmuştur (II doğru). 3 numaralı birey taşıyıcı olarak gösterilmemiştir; 7'nin taşıdığı a geni babası 4'ten gelir (III yanlış).")
# 6
GEM["P06"]=("""Two circular microscope views side by side, as seen through a light microscope eyepiece (black round border), showing human red blood cells on a pale background. View 1: about twenty normal red blood cells, all round, disc-shaped with a lighter centre, evenly spread. View 2: about twenty red blood cells of which most are clearly SICKLE (crescent, banana) shaped and elongated, with only three or four normal round cells among them. Same magnification and colour (light red) in both views. No text, no numbers, no scale bar.""",["1. görüntü","2. görüntü"])
t(tip="deney_yorumlama",kalip="görselli",z="orta",g="P06",
k="Orak hücre anemisi, çekinik bir genle (a) aktarılan kalıtsal bir kan hastalığıdır. Bir hastanede kuzen olan bir anne ile babanın ve çocuklarının kan örnekleri mikroskopta inceleniyor. Anne ve babanın örnekleri 1. görüntüye, çocuğun örneği ise 2. görüntüye benziyor.\n\n**Mikroskop görüntülerine göre anne, babanın ve çocuğun genotipleri hangi seçenekte doğru verilmiştir?**",
s=["Anne: Aa, Baba: Aa, Çocuk: aa","Anne: AA, Baba: AA, Çocuk: aa","Anne: Aa, Baba: AA, Çocuk: aa","Anne: aa, Baba: aa, Çocuk: aa"],
cel=[None,"AA genotipli ebeveynler çocuğa a geni aktaramaz; aa çocuk oluşamaz.",
     "Çocuk iki a geninden birini babadan almıştır; babanın AA olması mümkün değildir.",
     "Anne ve babanın kanı 1. görüntüdeki gibi normaldir; ikisi de hasta değildir."],
coz="2. görüntüde alyuvarların çoğu orak biçimindedir; çocuğun kanı bu görüntüye benzediği için çocuk hastadır ve genotipi aa'dır. Anne ve babanın örnekleri 1. görüntüdeki gibi normaldir, yani hasta değildirler. Çocuk a genlerinden birini anneden, birini babadan aldığına göre ikisi de taşıyıcıdır (Aa). C seçeneği, hastalık geninin tek ebeveynden gelmesini yeterli sanan öğrencinin seçimidir.")
# 7
CIZ["P07"]=tablo(["Ebeveynler","Aile\nsayısı","Çekinik hastalıklı\nçocuğu olan aile","Baskın hastalıklı\nçocuğu olan aile"],
   [["Akraba","500","14","3"],["Akraba değil","500","4","3"]],gen=(5.6,1.5))
t(tip="hipotez_sinama",kalip="tablolu",z="zor",g="P07",
k="Bir tıp fakültesinde çalışan araştırmacılar \"Akraba evliliği, yalnız çekinik genle aktarılan hastalıkların görülme olasılığını artırır.\" hipotezini sınıyor. Aynı bölgeden seçtikleri ailelerde temsilî sonuçlar tablodaki gibi çıkıyor.\n\n**Tablodaki sonuçlar araştırmacıların hipotezi için ne gösterir?**",
s=["Hipotezi destekler; çekinik hastalıkta akraba evliliği grubunda sayı fazladır, baskın hastalıkta iki grup eşittir.",
   "Hipotezi çürütür; çünkü akraba olmayan ailelerde de çekinik hastalıklı çocuklar vardır.",
   "Hipotezi çürütür; çünkü baskın hastalıklı çocuk sayısı iki grupta da sıfırdan büyüktür.",
   "Hipotez hakkında bilgi vermez; çünkü iki gruptaki aile sayıları farklıdır."],
cel=[None,"Hipotez akraba olmayanlarda hastalık hiç görülmez demiyor; olasılığın akraba evliliğinde arttığını söylüyor.",
     "Hipotez baskın hastalıkların hiç görülmediğini değil, akraba evliliğinin onları artırmadığını söyler; iki grupta sayılar eşittir.",
     "Tabloda iki grupta da 500 aile incelenmiştir; aile sayıları eşittir."],
coz="İki grupta da 500 aile incelendiği için sayılar doğrudan karşılaştırılabilir. Çekinik hastalıkta akraba evliliği grubunda 14, diğer grupta 4 aile vardır; baskın hastalıkta iki grupta da 3 aile vardır. Akraba evliliğinin yalnız çekinik hastalık sayısını artırması hipotezle uyumludur. B seçeneği, hipotezin \"olasılık artar\" dediğini \"yalnız akrabalarda görülür\" diye okuyan öğrencinin tuzağıdır.")
# 8
t(tip="gorus_degerlendirme",kalip="bağlam",z="kolay",
k="Sağlık bilgisi dersinde öğrenciler, kuzeniyle evlenmeyi düşünen bir gencin durumunu tartışıyor.\nFurkan: \"Ailede hiç hasta biri olmadığına göre bu evlilikte çocuklarda kalıtsal hastalık görülme olasılığı yoktur.\"\nDamla: \"Ailede hastalık genini taşıyıp belirtisini göstermeyen bireyler bulunabilir; bu yüzden olasılık sıfır denemez.\"\nOnur: \"Akraba evliliği, hastalık genlerini kendisi oluşturur.\"\n\n**Öğrencilerden hangisinin görüşü bilimsel olarak doğrudur?**",
s=["Yalnız Damla","Yalnız Furkan","Damla ve Onur","Furkan ve Onur"],
cel=[None,"Taşıyıcı bireyler hastalık göstermediği için ailede hasta bulunmaması taşıyıcı olmadığı anlamına gelmez.",
     "Onur yanılmaktadır; akraba evliliği yeni gen oluşturmaz, ailede var olan genlerin bir araya gelme olasılığını artırır.",
     "İki görüş de yanlıştır; taşıyıcılar gizli kalabilir ve akraba evliliği gen oluşturmaz."],
coz="Çekinik hastalık genini taşıyan (Aa) bireyler hastalığı göstermez; bu gen kuşaklar boyunca fark edilmeden aktarılabilir. Bu nedenle ailede hasta olmaması riskin sıfır olduğunu göstermez; Damla haklıdır. Akraba evliliği hastalık geni oluşturmaz, yalnız ortak atadan gelen aynı genin iki eşte de bulunma olasılığını artırır; Onur'un görüşü bu bakımdan yanlıştır.")
# 9
t(tip="model_benzetme",kalip="bağlam",z="orta",
k="Fen bilimleri öğretmeni akraba evliliğini bir benzetmeyle anlatıyor: \"Bir dede, elindeki desteden torunlarına rastgele kartlar dağıtıyor. Destede yalnız bir tane yırtık kart var. Aynı dededen kart alan iki torunun ikisinin de yırtık kartın bir kopyasını alma olasılığı, birbirini hiç tanımayan iki kişinin aynı yırtık kartı taşıma olasılığından çok daha yüksektir.\"\n\n**Öğretmenin benzetmesindeki yırtık kart ve iki torun neyi temsil eder?**",
s=["Yırtık kart ortak atadan gelen çekinik hastalık genini, iki torun ise kuzenleri temsil eder.",
   "Yırtık kart akraba evliliği sırasında oluşan yeni bir hastalık genini, iki torun ise kardeşleri temsil eder.",
   "Yırtık kart baskın hastalık genini, iki torun ise akraba olmayan iki kişiyi temsil eder.",
   "Yırtık kart hastalığın belirtilerini, iki torun ise hasta olan iki kişiyi temsil eder."],
cel=[None,"Kart dedenin destesinde zaten vardır; evlilikle yeni oluşmaz. Ayrıca aynı dededen kart alan torunlar kuzen de olabilir.",
     "Torunlar aynı dededen kart aldığı için akrabadır; ayrıca benzetme gizli kalabilen çekinik geni anlatır.",
     "Kartı almak hastalığı göstermek değil, geni taşımaktır; torunlar taşıyıcı olabilir ama hasta olmayabilir."],
coz="Benzetmede deste, ortak atanın genlerini; yırtık kart ise bu atanın taşıdığı çekinik hastalık genini temsil eder. Aynı dededen kart alan iki torun kuzenlerdir ve ikisinin de bu genin kopyasını taşıma olasılığı, akraba olmayan iki kişiye göre yüksektir. Bu iki kişi evlenirse çocuğun iki yırtık kart, yani aa genotipini alma olasılığı ortaya çıkar. B seçeneği, akraba evliliğinin gen oluşturduğunu sanan yanılgıyı içerir.")
# 10
CIZ["P08"]=kartlar([("1. çift",["Kadın: AA","Erkek: aa"]),("2. çift",["Kadın: Aa","Erkek: Aa"]),("3. çift",["Kadın: Aa","Erkek: AA"]),("4. çift",["Kadın: aa","Erkek: Aa"])],w=2.4,h=1.6,gen=(5.2,2.7),ncol=2)
t(tip="karar",kalip="görselli",z="orta",g="P08",
k="Bir genetik danışmanlık merkezinde dört çiftin çekinik bir hastalıkla ilgili genotipleri kartlara yazılmıştır. Danışman, çocuklarında hastalık görülme olasılığı en yüksek olan çiftle ilk görüşmeyi yapmak istiyor. A sağlıklı gen, a hastalık genidir.\n\n**Danışmanın kartlara göre ilk görüşmeyi yapması gereken çift hangisidir?**",
s=["4. çift","2. çift","1. çift","3. çift"],
cel=[None,"İki taşıyıcının çocuklarında hasta olma olasılığı 1/4'tür; 4. çiftte bu olasılık 1/2'dir.",
     "Erkek hasta olsa da kadın AA olduğu için çocukların hepsi Aa olur; hiçbiri hasta olmaz.",
     "Erkek AA olduğu için çocukların hiçbiri aa olamaz; olasılık sıfırdır."],
coz="Çocuğun hasta olması için iki ebeveynden de a alması gerekir. 1. çiftte (AA × aa) ve 3. çiftte (Aa × AA) bir ebeveyn hiç a vermediği için olasılık 0'dır. 2. çiftte (Aa × Aa) olasılık 1/4, 4. çiftte (aa × Aa) ise kadın her çocuğa a verdiğinden olasılık 1/2'dir. En yüksek olasılık 4. çifttedir; 1. çift, hasta bireyi olduğu için çekici bir çeldiricidir.")
# 11
t(tip="varsayim",kalip="bağlam",z="zor",
k="Bir sağlık broşüründe \"Akraba evlilikleri özellikle çekinik genle aktarılan hastalıkların görülme olasılığını artırır.\" yazıyor. Broşürü okuyan Hira, bir hastalık baskın bir genle (H) aktarılsaydı akraba evliliğinin bu hastalık için ne kadar önemli olacağını düşünüyor.\n\n**Hira'nın düşündüğü durum için aşağıdakilerden hangisi söylenebilir?**",
s=["Hastalık geni tek başına hastalığı ortaya çıkardığından taşıyan ebeveyn de hasta olur; eşlerin akraba olması riski belirgin biçimde artırmaz.",
   "Baskın hastalık genleri kuşaklar boyunca belirti göstermeden taşınır; akraba evliliği bu hastalıkta riski en çok artıran etkendir.",
   "Baskın bir genle aktarılan hastalık, yalnız iki eşin de taşıyıcı olduğu akraba evliliklerinde görülür.",
   "Baskın hastalık genleri çocuklara aktarılmadığı için akraba evliliğinin bu hastalıkla bir ilişkisi kurulamaz."],
cel=[None,"Gizli kalabilen genler çekinik genlerdir; baskın hastalık geni taşıyan kişide hastalık ortaya çıkar.",
     "Baskın genle aktarılan hastalık için tek bir H geni yeterlidir; iki eşin de geni taşıması gerekmez.",
     "Baskın genler de çocuklara aktarılır; hasta bir ebeveynin her çocuğu geni alabilir."],
coz="Baskın bir hastalık geni tek kopyası bulunduğunda bile hastalığı ortaya çıkarır; bu yüzden geni taşıyan kişi hastadır ve gen ailede gizli kalmaz. Çocuğun hasta olması için bir ebeveynden H alması yeterlidir; eşin akraba olup olmaması bu olasılığı belirgin biçimde değiştirmez. Akraba evliliğinin riski artırdığı durumlar, iki eşte de gizli bulunabilen çekinik genlerle aktarılan hastalıklardır.")
# 12
CIZ["P09"]=kartlar([("1. kart",["Kuzenlerin ortak","ataları vardır."]),("2. kart",["Akraba evliliğinden","doğan her çocuk","hasta doğar."]),("3. kart",["Taşıyıcı bireyler","hastalığı göstermez."]),("4. kart",["Evlilik öncesi tarama,","taşıyıcıları belirler."])],w=2.7,h=2.15,gen=(5.4,3.6),ncol=2)
t(tip="hata_bulma",kalip="görselli",z="orta",g="P09",
k="Okulun sağlık kulübü, akraba evlilikleriyle ilgili dört bilgi kartı hazırlayıp koridordaki panoya asıyor. Danışman öğretmen kartlardan birinde bilimsel bir hata olduğunu fark ediyor.\n\n**Panodaki kartlardan hangisinde bilimsel hata vardır?**",
s=["2. kart","1. kart","3. kart","4. kart"],
cel=[None,"Kuzenler aynı dede ve nineden gelir; ortak ataları vardır.",
     "Taşıyıcılar (Aa) bir sağlıklı gen taşıdığı için çekinik hastalığı göstermez.",
     "Evlilik öncesi testlerle eşlerin aynı hastalık genini taşıyıp taşımadığı öğrenilebilir."],
coz="Akraba evliliği, çocuklarda çekinik kalıtsal hastalık görülme olasılığını artırır ama her çocuğun hasta doğacağı anlamına gelmez. İki eş de taşıyıcı olsa bile her çocuğun hasta olma olasılığı 1/4'tür; eşlerden biri taşıyıcı değilse hiçbir çocuk hasta olmaz. Bu nedenle 2. karttaki bilgi hatalıdır. 3. kart, \"taşıyıcı\" ile \"hasta\" kavramlarını karıştıran öğrenciye yanlış gibi görünebilir.")
# 13
t(tip="surec_siralama",kalip="bağlam",z="orta",
k="Bir belgeselde, çekinik bir hastalık geninin bir aileden kuşaklar boyunca nasıl aktarıldığı anlatılıyor. Belgeseli izleyen Emre, olayları karışık sırayla not alıyor.\nK: Kuzenler evlenir ve ikisi de çocuğa birer hastalık geni aktarır.\nL: Dedenin taşıdığı hastalık geni oğluna ve kızına geçer.\nM: Çocuk aa genotipli olur ve hastalık ortaya çıkar.\nN: Dedenin oğlunun ve kızının çocukları, yani kuzenler, bu geni taşır.\n\n**Emre'nin notlarındaki olayların doğru sıralaması hangisidir?**",
s=["L, N, K, M","N, L, K, M","L, K, N, M","K, L, N, M"],
cel=[None,"Kuzenlerin geni taşıması için önce genin dededen onların ebeveynlerine geçmesi gerekir.",
     "Kuzenler evlenmeden önce geni kendi ebeveynlerinden almış olmalıdır; N, K'den önce gelir.",
     "Çocuğa gen aktarılması, genin önceki kuşaklarda aktarılmasından sonra gerçekleşir."],
coz="Önce dedenin taşıdığı a geni çocuklarına (bir oğlu ve bir kızı) geçer (L). Bu kardeşlerin çocukları olan kuzenler de geni taşır (N). Kuzenler evlenip ikisi de çocuğa a geni aktarırsa (K), çocuk aa olur ve hastalık ortaya çıkar (M). Sıralama kuşakların sırasını izler; C seçeneği evliliği kuzenlerin geni almasından önceye koymuştur.")
# 14
CIZ["P10"]=kartlar([("1. çift",["Anneleri kız kardeştir.","Ortak ataları:","dede ve nine"]),("2. çift",["Dedeleri kardeştir.","Ortak ataları:","büyük dede ve büyük nine"]),("3. çift",["Aralarında kan bağı","yoktur.","Ortak ataları: yok"])],w=3.0,h=1.9,gen=(6,1.6),fs=9)
t(tip="karsilastirma",kalip="görselli",z="zor",g="P10",
k="Bir genetik danışman, aynı ilçeden gelen ve ailelerinde aynı çekinik hastalığın görüldüğü üç çiftin bilgilerini kartlara not ediyor. Ortak ata ne kadar yakın kuşaktaysa, iki eşin bu atadan gelen aynı geni taşıma olasılığı o kadar yüksektir.\n\n**Kartlardaki çiftlerin, ikisinin de aynı hastalık genini taşıma olasılıkları büyükten küçüğe nasıl sıralanır?**",
s=["1, 2, 3","2, 1, 3","3, 2, 1","1, 3, 2"],
cel=[None,"2. çiftin ortak atası bir kuşak daha uzaktadır; aynı geni taşıma olasılıkları 1. çifte göre düşüktür.",
     "Kan bağı olmayan çiftin aynı geni taşıma olasılığı en düşüktür; sıralama ters kurulmuştur.",
     "Uzak akraba bile olsa ortak atası olan 2. çift, akraba olmayan 3. çiftten önce gelir."],
coz="1. çiftteki eşlerin anneleri kardeştir; yani eşler birinci dereceden kuzendir ve ortak ataları yalnız iki kuşak yukarıdadır. 2. çiftteki eşlerin dedeleri kardeştir; ortak ataları üç kuşak yukarıdadır ve aynı geni taşıma olasılıkları daha düşüktür. 3. çiftin ortak atası yoktur; aynı geni taşımaları ancak rastlantıyla olur. Sıralama 1, 2, 3'tür.")
# 15
t(tip="olumsuz_kok",kalip="bağlam",z="kolay",
k="Bir aile sağlığı merkezi, çekinik kalıtsal hastalıkların görülme olasılığını azaltmak için halka yönelik bir bilgilendirme broşürü hazırlıyor.\n\n**Aşağıdakilerden hangisi broşürde kalıtsal hastalık riskini azaltan bir öneri olarak yer <u>alamaz</u>?**",
s=["Akraba evliliği yapan çiftlerin daha çok çocuk sahibi olması",
   "Evlenecek çiftlerin evlilik öncesi tarama testleri yaptırması",
   "Ailesinde kalıtsal hastalık bulunanların genetik danışmanlık alması",
   "Yakın akrabalar arasında evliliklerin tercih edilmemesi"],
cel=[None,"Tarama testleri, eşlerin aynı hastalığın taşıyıcısı olup olmadığını ortaya çıkarır; riski azaltmaya yöneliktir.",
     "Genetik danışmanlık, ailedeki riskin öğrenilip bilinçli karar verilmesini sağlar.",
     "Yakın akraba evliliklerinden kaçınmak, aynı çekinik genin iki eşte de bulunma olasılığını azaltır."],
coz="Tarama testleri, genetik danışmanlık ve yakın akraba evliliklerinden kaçınmak, iki eşin de aynı çekinik geni taşıma ya da bu durumun fark edilmeme olasılığını azaltır. Çocuk sayısının artırılması ise her çocuk için hastalık olasılığını değiştirmez; tam tersine hasta çocuk sayısının artma ihtimalini yükseltir. Bu nedenle A seçeneği bir öneri olarak yer alamaz.")
# 16
t(tip="dy_dizi",kalip="bağlam",z="orta",
k="Ceren, akraba evlilikleri konusunun sonunda kendini değerlendirmek için aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak işaretleyecek.\n\n• Taşıyıcı bir birey, hastalık genini çocuklarına aktarabilir.\n• Akraba evliliği yapan her çiftin çocuğu kalıtsal bir hastalıkla doğar.\n• Akraba olmayan iki taşıyıcının çocuğunda da çekinik hastalık görülebilir.\n• Kuzenler arasında kan bağı yoktur.\n\n**Ceren'in ifadeleri yukarıdan aşağıya doğru işaretlemesi hangisi olmalıdır?**",
s=["D, Y, D, Y","D, Y, Y, Y","Y, Y, D, D","D, D, D, Y"],
cel=[None,"Akraba olmayan iki taşıyıcı da çocuklarına birer a geni aktarabilir; üçüncü ifade doğrudur.",
     "Taşıyıcının bir a geni vardır ve bu geni çocuğuna aktarabilir; ilk ifade doğrudur.",
     "Akraba evliliği hastalık olasılığını artırır ama her çocuğun hasta doğacağını göstermez; ikinci ifade yanlıştır."],
coz="Taşıyıcı (Aa) birey gametlerinin yarısıyla a genini aktarır (D). Akraba evliliğinde hastalık olasılığı artar ama eşlerin ikisi taşıyıcı olsa bile her çocuk için olasılık 1/4'tür; her çocuk hasta doğmaz (Y). Akraba olmayan iki taşıyıcının da aa çocuğu olabilir (D). Kuzenlerin ortak dede ve ninesi olduğundan aralarında kan bağı vardır (Y).")
# 17
CIZ["P11"]=agac(["Akraba evliliği, kan bağı olan kişilerin evlenmesidir.",
  "Taşıyıcı bir birey çekinik hastalığın belirtilerini gösterir.","Akraba evliliği, hastalık genlerini yeni baştan oluşturur.",
  "Akraba evliliği çekinik hastalık görülme olasılığını artırır.","Kuzenler ortak atalardan aynı genleri almış olabilir.",
  "Evlilik öncesi tarama testleri taşıyıcıları belirleyebilir.","Kalıtsal hastalıklar mikroplarla bulaşır."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P11",kurgu="KG6",
 k="Aile sağlığı merkezinin bekleme salonundaki dokunmatik ekranda bir tanılayıcı ağaç var. Songül Hanım ilk kutudan başlayıp 4. çıkışa ulaşınca ekranda \"Yolunuzda 1 hatalı karar var.\" yazısı beliriyor.\n\n**Songül Hanım'ı 4. çıkışa götüren hatalı karar hangi ifadeyle ilgilidir?**",
 s=["Kuzenler ortak atalardan aynı genleri almış olabilir.",
 "Taşıyıcı bir birey çekinik hastalığın belirtilerini gösterir.",
 "Akraba evliliği, kan bağı olan kişilerin evlenmesidir.",
 "Akraba evliliği çekinik hastalık görülme olasılığını artırır."],
 cel=[None,
 "Songül Hanım bu ifadeye Y demiştir; taşıyıcı bireyde hastalık görülmediği için kararı doğrudur.",
 "İlk ifadeye D demiştir; tanım doğru olduğu için bu kararda hata yoktur.",
 "Bu kutuya ikinci ifadede D diyenler gelir; 4. çıkışa giden yol buradan geçmez."],
 coz="4. çıkışın yolu D, Y, Y'dir. İlk iki karar doğrudur: akraba evliliği kan bağı olan kişilerin evlenmesidir ve taşıyıcı birey hastalığın belirtilerini göstermez. Kuzenler ortak büyükanne ve büyükbabadan aynı genleri almış olabilir; bu ifade doğru olduğu hâlde Y seçilmiştir. D seçilseydi 3. çıkışa ulaşılırdı.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 18
CIZ["P12"]=cizgi_g([2000,2005,2010,2015,2020],[[24,22,20,18,15],[30,27,25,22,19]],["Akraba evliliği oranı (%)","Çekinik hastalıklı doğum (10 000'de)"],"Yıl","",stil=("-o","-s"),iki_eksen=True,gen=(5.6,3.1))
t(tip="veri_yorumlama",kalip="grafikli",z="zor",g="P12",
k="Bir ilçe sağlık müdürlüğü, yirmi yıl boyunca ilçedeki akraba evliliği oranını ve çekinik kalıtsal hastalıkla doğan bebek sayısını izleyip temsilî verilerle grafiğe döküyor.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
s=["Akraba evliliği oranı azaldıkça çekinik hastalıklı doğum sayısı da azalmıştır.",
   "Çekinik hastalıklı doğumların tek nedeni akraba evlilikleridir.",
   "2020'de ilçede akraba evliliği yapan hiçbir çiftin hasta çocuğu olmamıştır.",
   "Akraba evliliği oranı azaldıkça taşıyıcı bireylerin sayısı sıfıra inmiştir."],
cel=[None,"Grafik iki değişkenin birlikte azaldığını gösterir; akraba olmayan taşıyıcıların da hasta çocuğu olabileceği için tek neden olduğu söylenemez.",
     "Grafik yalnız toplam sayıları gösterir; akraba evliliği yapan çiftlerin çocuklarına ait ayrı bir bilgi vermez.",
     "Grafikte taşıyıcı birey sayısıyla ilgili bir veri yoktur."],
coz="Grafikte akraba evliliği oranı 2000'de %24'ten 2020'de %15'e düşmüş, aynı dönemde çekinik hastalıklı doğumlar 10 000'de 30'dan 19'a inmiştir; iki değer birlikte azalmıştır. Bu durum akraba evliliğinin bu hastalıkların görülme olasılığını artırdığı bilgisiyle uyumludur. Ancak hastalıklı doğumlar sıfıra inmemiştir; akraba olmayan taşıyıcıların çocuklarında da hastalık görülebileceği için \"tek neden\" denemez.")
# 19
GEM["P13"]=("""One panel, a warm family portrait in a living room, everyone standing side by side in a row, front view, natural proportions. From left to right: a father, a mother, and their three school-age children. The father, the mother, the first child and the third child have medium-dark hair and normal skin tone. The SECOND child (in the middle of the children) has albinism: very white hair, very pale skin and very light eyelashes and eyebrows, wearing sunglasses pushed up on the head. Everyone is smiling and dressed casually. No text, no numbers.""",["Baba","Anne","1. çocuk","2. çocuk","3. çocuk"])
t(tip="neden_sonuc",kalip="görselli",z="kolay",g="P13",
k="Albinizm, deride ve saçta renk maddesinin oluşmamasıyla ortaya çıkan, çekinik bir genle (a) aktarılan kalıtsal bir durumdur. Birbirinin kuzeni olan bir anne ile babanın ve çocuklarının aile fotoğrafı çekiliyor.\n\n**Fotoğraftaki çocuklardan birinde albinizm görülmesinin nedeni aşağıdakilerden hangisidir?**",
s=["Anne ile babanın ikisinin de taşıyıcı olup bu çocuğa birer a geni aktarması",
   "Bu çocuğa yalnız babadan bir a geni geçmesi",
   "Akraba evliliği nedeniyle anne ve babada yeni bir a geninin oluşması",
   "Çocuğun güneşte yeterince kalmadığı için renk maddesi üretememesi"],
cel=[None,"Çekinik bir özelliğin görülmesi için iki a geni gerekir; tek a geni taşıyan çocuk taşıyıcı olur.",
     "Akraba evliliği yeni gen oluşturmaz; a geni ailede önceden vardır.",
     "Albinizm kalıtsaldır; güneşte kalma süresi bu durumu ortaya çıkarmaz."],
coz="Fotoğrafta anne ve babanın saç ve ten rengi normaldir; ikisi de albinizm göstermez. Buna rağmen 2. çocukta albinizm görüldüğüne göre çocuğun genotipi aa'dır ve a genlerinden birini anneden, birini babadan almıştır. Anne ve baba taşıyıcıdır (Aa). Kuzen olmaları, ortak atalarından gelen aynı a genini taşıma olasılıklarını artırmıştır; C seçeneği ise akraba evliliğinin gen oluşturduğunu sanan yanılgıdır.")
# 20
t(tip="karar",kalip="uzun şıklı",z="kolay",
k="Evlenmeye karar veren iki kuzen, evlilik öncesi yaptırdıkları tarama testinde ikisinin de talasemi (Akdeniz anemisi) taşıyıcısı olduğunu öğreniyor. Talasemi çekinik bir genle aktarılır.\n\n**Bu çiftin yapması en uygun davranış aşağıdakilerden hangisidir?**",
s=["Bir genetik danışmana başvurup çocuklarında hastalık görülme olasılığı hakkında bilgi almak",
   "Taşıyıcılık hastalık olmadığı için sonucu önemsememek ve kimseyle paylaşmamak",
   "Taşıyıcılığın tedavisi için hemen ilaç kullanmaya başlamak",
   "Testi aylar sonra tekrarlayıp taşıyıcılığın geçip geçmediğini kontrol etmek"],
cel=[None,"İki eş de taşıyıcı olduğunda her çocuğun hasta olma olasılığı 1/4'tür; bu bilgi önemsenmelidir.",
     "Taşıyıcılık bir hastalık değildir; ilaçla ortadan kaldırılamaz ve kişi belirti göstermez.",
     "Taşıyıcılık kalıtsaldır; zamanla geçmez, test sonucu değişmez."],
coz="İki eş de taşıyıcı (Aa) olduğunda her çocuğun talasemi hastası (aa) olma olasılığı 1/4'tür. Bu durumda en doğru davranış, bir genetik danışmana başvurarak riski ve seçenekleri öğrenmektir. Taşıyıcılık bir hastalık olmadığı için ilaçla tedavi edilmez ve kalıtsal olduğu için zamanla değişmez; bu yüzden C ve D seçenekleri yanlış bir anlayışa dayanır.")
# 21
CIZ["P14"]=soyagaci({1:(0,2,"E","T","1"),2:(1.5,2,"K","S","2"),3:(3.0,2,"E","S","3"),4:(4.5,2,"K","T","4"),
   5:(.75,0,"E","T","5"),6:(3.75,0,"K","T","6"),7:(2.25,-2,"E","?","7")},
   [(1,2,False),(3,4,False),(5,6,True)],[(0,[5]),(1,[6]),(2,[7])],gen=(5.8,3.3))
t(tip="oran_hesabi",kalip="görselli",z="kolay",g="P14",
k="Bir hastanenin genetik birimi, evli bir çiftin ailesini soy ağacına işliyor. Soy ağacındaki 7 numaralı birey çiftin doğacak çocuğunu göstermektedir. Hastalık çekinik bir genle aktarılır.\n\n**Soy ağacına göre 7 numaralı çocuğun bu hastalıkla doğma olasılığı kaçtır?**",
s=["1/4","1/2","3/4","0"],
cel=[None,"1/2, ebeveynlerden biri hasta (aa), diğeri taşıyıcı olsaydı geçerli olurdu.",
     "3/4, çocuğun hasta olmama olasılığıdır.",
     "İki ebeveyn de taşıyıcı olduğundan çocuğun iki a geni alma olasılığı vardır."],
coz="Soy ağacında 5 ve 6 numaralı bireyler yarı dolu sembolle gösterilmiştir; ikisi de taşıyıcıdır (Aa) ve çift çizgi aralarındaki akraba evliliğini gösterir. Aa × Aa çaprazlamasında çocuğun aa olma olasılığı 1/4'tür. 3/4 seçeneği, sağlıklı doğma olasılığını hasta doğma olasılığıyla karıştıran öğrencinin seçimidir.")
# 22
CIZ["P15"]=punnett(["A","a"],["A","a"],[["AA","Aa"],["Aa","aa"]],baslik="Gizem'in notu: Aa × Aa\nSonuç: Sağlıklı görünen çocukların hepsi taşıyıcıdır.",gen=(3.9,3.4))
t(tip="hata_bulma",kalip="görselli",z="zor",g="P15",
k="Gizem, çekinik bir hastalık bakımından taşıyıcı iki ebeveynin çocuklarını çaprazlama tablosuyla inceliyor ve tablonun altına bir sonuç yazıyor. A sağlıklı gen, a hastalık genidir.\n\n**Gizem'in notundaki tablo ve sonuç için aşağıdakilerden hangisi doğrudur?**",
s=["Tablo doğrudur; ancak sağlıklı görünen çocukların bir kısmı AA olduğu için sonuç yanlıştır.",
   "Tablo yanlıştır; taşıyıcı bir ebeveynin gametlerinin hepsi a geni taşımalıdır.",
   "Tablo ve sonuç doğrudur; a geni taşımayan çocuk oluşamaz.",
   "Tablo doğrudur; ancak hasta çocuk olasılığı 1/4 değil 1/2 olduğu için sonuç yanlıştır."],
cel=[None,"Taşıyıcı (Aa) ebeveynin gametlerinin yarısı A, yarısı a taşır; tablodaki gametler doğrudur.",
     "Tabloda AA hücresi vardır; bu çocuk a geni taşımaz, dolayısıyla taşıyıcı değildir.",
     "Tabloda dört hücreden yalnız biri aa'dır; hasta çocuk olasılığı 1/4'tür. Ayrıca Gizem'in sonucu bu konuda değildir."],
coz="Gizem'in tablosu doğrudur: hücrelerde AA, Aa, Aa ve aa vardır. Sağlıklı görünen çocuklar AA ve Aa genotiplileridir; bunların içindeki AA çocuk hastalık genini taşımaz. Bu nedenle \"sağlıklı görünen çocukların hepsi taşıyıcıdır\" sonucu yanlıştır; sağlıklı görünen çocukların yaklaşık 2/3'ü taşıyıcıdır. C seçeneği tablodaki AA hücresini gözden kaçıran öğrencinin seçimidir.")
# 23

t(tip="karar",kalip="uzun şıklı",z="orta",kurgu="KG8",
k="Bir belediye, akraba evliliklerinin genetik sonuçları için otobüs duraklarına asılacak bir afiş hazırlıyor. Afişteki sözün üç ölçütü karşılaması isteniyor: bilimsel olarak doğru olması, kesin olmayan bir sonucu kesinmiş gibi göstermemesi ve yapılabilecek bir şey önermesi.\n\n**Belediyenin üç ölçütünü birden karşılayan afiş sözü aşağıdakilerden hangisidir?**",
s=["Kuzen evliliğinde kalıtsal hastalık riski artar; evlenmeden önce tarama testi yaptırın.",
   "Kuzeniyle evlenenlerin çocukları hasta doğar; akrabanızla evlenmekten vazgeçin.",
   "Ailesinde hasta bulunmayan kuzenlerde risk yoktur; tarama testine zaman ayırmayın.",
   "Kuzen evliliğinde çekinik genler baskın hâle gelir; çocuklarınıza test yaptırın."],
cel=[None,"Akraba evliliği riski artırır ama her çocuğun hasta doğacağını göstermez; söz, olasılığı kesin sonuç gibi vermektedir.",
     "Taşıyıcılar hastalık belirtisi göstermez; ailede hasta bulunmaması riskin olmadığı anlamına gelmez, ikinci öneri de yanlıştır.",
     "Evlilik genlerin çekinik ya da baskın olmasını değiştirmez; sözün ilk bölümü bilimsel olarak yanlıştır."],
coz="A seçeneğindeki söz riskin arttığını söyler, çocukların kesin hasta olacağını söylemez ve uygulanabilir bir adım önerir; üç ölçüt de karşılanır. B seçeneği olasılığı kesin sonuca çevirir. C seçeneği taşıyıcıların belirti göstermediğini göz ardı eder. D seçeneği ise akraba evliliğinin genin özelliğini değiştirdiğini ileri sürer; oysa değişen, aynı çekinik genin iki eşte de bulunma olasılığıdır.")
# 24
t(tip="deney_tasarimi",kalip="uzun şıklı",z="zor",
k="Bir halk sağlığı uzmanı, \"Akraba evliliği çocuklarda çekinik kalıtsal hastalık görülme olasılığını artırır.\" hipotezini bir ilde sınamak istiyor.\n\n**Uzmanın hipotezini sınamak için toplaması gereken en uygun veri aşağıdakilerden hangisidir?**",
s=["Aynı ilde, akraba olan ve olmayan eşit sayıda çiftin çocuklarında çekinik kalıtsal hastalık görülme sıklığı",
   "Yalnız akraba evliliği yapmış çiftlerin çocuklarında görülen çekinik kalıtsal hastalık sayısı",
   "İldeki bütün çocukların boy ve kilo ölçümleri",
   "Akraba olan çiftlerin evlenme yaşları ile çocuk sayıları"],
cel=[None,"Karşılaştırma grubu olmadan akraba evliliğinin olasılığı artırıp artırmadığı anlaşılamaz.",
     "Boy ve kilo, çekinik kalıtsal hastalıklarla ilgili hipotezi sınamaz.",
     "Evlenme yaşı ve çocuk sayısı hipotezdeki değişkenler değildir; hastalık sıklığı ölçülmemektedir."],
coz="Hipotezde bağımsız değişken ebeveynlerin akraba olup olmaması, bağımlı değişken çocuklarda çekinik kalıtsal hastalık görülme sıklığıdır. Bunu sınamak için iki grubun aynı bölgeden ve benzer büyüklükte seçilip hastalık sıklıklarının karşılaştırılması gerekir. B seçeneği güçlü bir çeldiricidir; ancak tek grupla \"artış\" olup olmadığı anlaşılamaz.")
# 25
CIZ["P17"]=tablo(["Grup","Ebeveynler","Aile sayısı","Ailelerin yaşadığı yer"],[["1. grup","Kuzen","300","Kırsal ilçeler"],["2. grup","Akraba değil","60","Büyükşehir merkezi"]],gen=(5.4,1.3))
t(tip="deney_tasarimi",kalip="tablolu",z="orta",g="P17",
k="Tıp fakültesi öğrencisi Selin, akraba evliliğinin çekinik kalıtsal hastalıklara etkisini araştırmak için bir plan hazırlıyor. Danışman hocası, plandaki grupların karşılaştırmaya uygun olmadığını söylüyor.\n\n**Selin'in plan tablosundaki gruplar nasıl düzenlenirse karşılaştırma daha güvenilir olur?**",
s=["İki grup aynı bölgeden ve birbirine yakın sayıda aileden oluşturulmalıdır.",
   "Akraba olmayan grup tamamen çıkarılıp yalnız kuzen aileleri incelenmelidir.",
   "Kuzen ailelerinin sayısı daha da artırılıp 1000'e çıkarılmalıdır.",
   "Gruplar yalnız çocuğu hasta olan ailelerden seçilmelidir."],
cel=[None,"Karşılaştırma grubu çıkarılırsa akraba evliliğinin etkisi anlaşılamaz.",
     "Yalnız bir grubun büyütülmesi, iki grup arasındaki sayı ve bölge farkını gidermez.",
     "Yalnız hasta çocuklu aileler seçilirse hastalık sıklığı karşılaştırılamaz."],
coz="Tabloda gruplar hem aile sayısı (300 ve 60) hem de yaşanılan yer (kırsal ilçeler ve büyükşehir merkezi) bakımından farklıdır. Bu durumda iki grup arasındaki fark yalnız akrabalığa bağlanamaz; bölgeye özgü başka etkenler de sonuca karışır. Güvenilir karşılaştırma için gruplar aynı bölgeden, yakın sayıda aileyle oluşturulmalıdır.")
# 26
CIZ["P18"]=torbalar([("#90caf9",6),("#37474f",6)],[("#90caf9",12)],et=("Anne torbası","Baba torbası"))
t(tip="model_benzetme",kalip="görselli",z="kolay",g="P18",
k="Biyoloji öğretmeni, çekinik bir hastalığın aktarımını iki torba ve boncuklarla modelliyor. Açık mavi boncuk sağlıklı geni (A), koyu gri boncuk hastalık genini (a) temsil ediyor. Her denemede iki torbadan rastgele birer boncuk çekilip bir çocuk oluşturuluyor ve boncuklar geri konuyor.\n\n**Öğretmenin torbalarıyla yapılan denemelerde hasta (aa) çocuk oluşma olasılığı kaçtır?**",
s=["0","1/4","1/2","3/4"],
cel=[None,"1/4, iki torbada da koyu boncuk bulunsaydı (Aa × Aa) beklenirdi.",
     "1/2, taşıyıcı çocuk (Aa) oluşma olasılığıdır; hasta çocuk için iki koyu boncuk gerekir.",
     "Bu oran sağlıklı görünen çocukların oranına benzer; hasta çocuk oluşamaz."],
coz="Anne torbasında açık ve koyu boncuklar eşit sayıdadır; anne taşıyıcıdır (Aa). Baba torbasında yalnız açık mavi boncuk vardır; baba hastalık genini taşımaz (AA). Babadan her zaman A geldiği için hiçbir çocuk aa olamaz; hasta çocuk olasılığı 0'dır. Çocukların yarısı taşıyıcı olabilir; 1/2 seçeneği taşıyıcılığı hastalıkla karıştıran öğrencinin seçimidir.")
# 27

def _iki_grup():
    def fn(ax):
        ax.set_xlim(-.2,10.2); ax.set_ylim(-.3,5.3); ax.axis("off")
        _kt(ax,5,4.7,"Bölgede doğan 10 000 çocuk",fs=10,fc="#fffde7",ec="#8d6e63")
        for x,b,n,h,c in ((2.4,"Ebeveynleri akraba","2000 çocuk","24 çocuk hasta","#ffebee"),(7.6,"Ebeveynleri akraba değil","8000 çocuk","16 çocuk hasta","#e3f2fd")):
            _ok(ax,(5,4.3),(x,3.35)); _kt(ax,x,2.75,b+"\n"+n,fs=10,fc=c); _ok(ax,(x,2.15),(x,1.2)); _kt(ax,x,.75,h,fs=10,fc="white")
    return (fn,(5.6,3))
CIZ["P71"]=_iki_grup()
t(tip="varsayim",kalip="görselli",z="zor",g="P71",kurgu="KG5",islev="Öğrenci iki gruptaki çocuk ve hasta sayılarını yalnız görselden alır.",
k="Bir araştırma ekibi, bir bölgede belirli bir dönemde doğan çocuklarda çekinik kalıtsal bir hastalığın dağılımını şemayla özetliyor. Veriler temsilîdir. Ekip, bölgede hiç akraba evliliği yapılmasaydı sonucun ne olacağını tahmin etmek istiyor. Tahminde toplam çocuk sayısı ve akraba olmayan gruptaki hastalık oranı aynı kabul ediliyor.\n\n**Ekibin varsayımına göre bölgedeki hasta çocuk sayısının yaklaşık kaç olması beklenir?**",
s=["16","20","24","40"],sira=True,dogru="20",
cel=["16, yalnız 8000 çocukta görülen sayıdır; varsayımda aynı oran 10 000 çocuğun tamamına uygulanmalıdır.",None,
     "24, akraba evliliği grubundaki hasta sayısıdır; varsayımda bu grup hiç bulunmamaktadır.",
     "40, şemadaki bugünkü toplamdır; akraba evliliği grubundaki yüksek oran ortadan kalkınca toplam azalır."],
coz="Şemada akraba olmayan ebeveynlerin 8000 çocuğundan 16'sı hastadır; oran 1000'de 2'dir. Bölgedeki 10 000 çocuğun hepsi bu gruptan olsaydı yaklaşık 20 çocuk hasta olurdu. Bugünkü toplam 24 + 16 = 40 olduğundan sayı yarıya inerdi ama sıfır olmazdı. Çünkü akraba olmayan iki kişi de aynı çekinik genin taşıyıcısı olabilir. 16 seçeneği, akraba grubundaki 2000 çocuğu hesaptan çıkaran öğrencinin sonucudur.")
# 28
CIZ["P20"]=soyagaci({1:(0,2,"E","T","1"),2:(1.5,2,"K","T","2"),3:(3.6,2,"E","S","3"),4:(5.1,2,"K","T","4"),
   5:(-.4,0,"K","S","5"),6:(.75,0,"E","H","6"),7:(1.9,0,"K","T","7"),8:(3.7,0,"E","T","8"),9:(5.0,0,"K","S","9")},
   [(1,2,False),(3,4,False)],[(0,[5,6,7]),(1,[8,9])],gen=(6,2.8))
t(tip="olumsuz_kok",kalip="görselli",z="orta",g="P20",
k="Bir hastanenin talasemi biriminde, iki ailenin soy ağacı birlikte çiziliyor. Talasemi çekinik bir genle (a) aktarılır; taşıyıcılar testle belirlenip yarı dolu sembolle gösterilmiştir.\n\n**Soy ağacına göre aşağıdakilerden hangisi <u>söylenemez</u>?**",
s=["8 numaralı birey hastalık genini annesinden değil babasından almıştır.",
   "6 numaralı birey hastalık genlerini anne ve babasının ikisinden de almıştır.",
   "5 numaralı birey anne ve babasından birer A geni almıştır.",
   "7 ile 8 numaralı bireyler evlenirse çocuklarında talasemi görülebilir."],
cel=[None,"6 numaralı birey hastadır (aa); a genlerinden biri anneden, biri babadan gelmiştir. Bu söylenebilir.",
     "5 numaralı birey sağlıklı ve taşıyıcı olmayan (AA) olarak gösterilmiştir; iki ebeveynden de A almıştır. Bu söylenebilir.",
     "7 ve 8 numaralı bireylerin ikisi de taşıyıcıdır; çocuklarında aa genotipi oluşabilir. Bu söylenebilir."],
coz="Soy ağacında 8 numaralı bireyin babası 3 taşıyıcı değildir (AA), annesi 4 ise taşıyıcıdır. 8 numaralı bireyin a geni babasından gelemez; annesinden gelmiştir. Bu yüzden A seçeneğindeki yargı söylenemez. 6 numaralı hasta birey iki taşıyıcı ebeveynden birer a almıştır; 7 ve 8 taşıyıcı olduğundan evlenirlerse çocuklarında hastalık görülebilir.")
# 29
t(tip="neden_sonuc",kalip="bağlam",z="orta",
k="Bir köyde yaşayan yaşlılar, yıllardır köyde hiç görülmeyen bir kalıtsal hastalığın, birbirinin kuzeni olan genç bir çiftin bebeğinde ortaya çıktığını anlatıyor. Doktor, hastalığın çekinik bir genle aktarıldığını söylüyor.\n\n**Hastalığın kuşaklar boyunca fark edilmeden bu bebekte ortaya çıkmasının nedeni aşağıdakilerden hangisidir?**",
s=["Hastalık geni ailede taşıyıcı bireylerde belirti vermeden kuşaktan kuşağa aktarılmış, kuzen çiftin ikisinden de bebeğe geçmiştir.",
   "Hastalık geni kuzenlerin evlendiği gün kendiliğinden oluşmuş ve bebeğe geçmiştir.",
   "Köyde bulaşıcı bir mikrop yayılmış ve bebekte kalıtsal hastalığa dönüşmüştür.",
   "Bebeğin yalnız annesinden aldığı tek bir hastalık geni, belirtilerin ortaya çıkması için yeterli olmuştur."],
cel=[None,"Evlilik gen oluşturmaz; gen ailede önceden vardı.",
     "Kalıtsal hastalıklar mikropla bulaşmaz; genlerle aktarılır.",
     "Çekinik hastalığın görülmesi için iki hastalık geni gerekir; tek gen taşıyıcılık oluşturur."],
coz="Çekinik hastalık genini taşıyan bireyler (Aa) hastalığı göstermez; bu yüzden gen kuşaklar boyunca fark edilmeden aktarılabilir. Kuzenler ortak atalarından aynı geni almış olabilir; ikisi de taşıyıcıysa bebeğe birer a geni geçince bebek aa olur ve hastalık ortaya çıkar. D seçeneği, tek a geninin hastalığı göstermeye yettiğini sanan öğrencinin seçimidir.")
# 30
CIZ["P21"]=tablo(["Çift grubu","Taranan çift sayısı","İki eşi de aynı hastalığın\ntaşıyıcısı çıkan çift"],[["Akraba","400","12"],["Akraba değil","1600","8"]],gen=(5.2,1.4))
t(tip="veri_yorumlama",kalip="tablolu",z="orta",g="P21",
k="Bir ilde bir yıl boyunca evlilik öncesi tarama yaptıran çiftlerin sonuçları temsilî verilerle tabloda özetleniyor.\n\n**Tablodaki verilere göre iki eşin de aynı hastalığın taşıyıcısı çıkma oranı için aşağıdakilerden hangisi doğrudur?**",
s=["Akraba çiftlerde, akraba olmayanlara göre yaklaşık 6 kat fazladır.",
   "Akraba olmayan çiftlerde daha yüksektir; çünkü bu grupta çift sayısı fazladır.",
   "İki grupta da yaklaşık aynıdır; çünkü iki grupta da taşıyıcı çiftler vardır.",
   "Akraba çiftlerde, akraba olmayanlara göre yaklaşık 1,5 kat fazladır."],
cel=[None,"Sayılar değil oranlar karşılaştırılmalıdır; akraba olmayanlarda 1600 çiftten yalnız 8'i taşıyıcıdır.",
     "İki grupta da taşıyıcı çift bulunması oranların eşit olduğunu göstermez.",
     "12 ile 8 sayıları doğrudan oranlanmıştır; grupların çift sayıları farklı olduğu için önce oran hesaplanmalıdır."],
coz="Oran için taşıyıcı çift sayısı taranan çift sayısına bölünür: akraba çiftlerde 12/400 = 3/100, akraba olmayanlarda 8/1600 = 0,5/100'dür. 3, 0,5'in 6 katıdır. B ve D seçenekleri, grup büyüklüklerini hesaba katmadan yalnız ham sayıları karşılaştıran öğrencilerin tuzağıdır.")
# 31
CIZ["P22"]=tablo(["Kişi","Genotip","Hastalık belirtisi","Çocuğuna a geni\naktarabilir mi?"],[["Ayla","AA","Yok","Hayır"],["Banu","Aa","Yok","Evet"],["Ceyda","aa","Var","Evet"]],gen=(5.2,1.7))
t(tip="karsilastirma",kalip="tablolu",z="kolay",g="P22",
k="Fen bilimleri ders kitabındaki bir tabloda, çekinik bir hastalık bakımından üç kişinin bilgileri karşılaştırılmıştır.\n\n**Kitaptaki tabloya göre aşağıdaki karşılaştırmalardan hangisi doğrudur?**",
s=["Banu ve Ceyda çocuklarına hastalık genini aktarabilir ama hastalık yalnız Ceyda'da görülür.",
   "Ayla ve Banu'nun genotipleri farklı olduğu için ikisinden birinde hastalık belirtisi görülür.",
   "Hastalık genini aktarabilen tek kişi, hastalık belirtisi gösteren Ceyda'dır.",
   "Banu taşıyıcı olduğu için hastalık belirtileri Ceyda'dan daha hafif görülür."],
cel=[None,"Ayla ve Banu'nun ikisinde de belirti yoktur; genotip farkı görünüşe yansımaz.",
     "Tabloda Banu'nun da a geni aktarabildiği belirtilmiştir.",
     "Tabloda Banu'da hastalık belirtisi yoktur; taşıyıcı bireyler hastalığı göstermez."],
coz="Tabloda Banu (Aa) ve Ceyda (aa) a geni taşıdığı için çocuklarına bu geni aktarabilir. Banu'da sağlıklı A geni de bulunduğundan hastalık belirtisi yoktur; belirti yalnız iki a geni taşıyan Ceyda'da görülür. Ayla ile Banu'nun görünüşü aynı olsa da genotipleri farklıdır. C seçeneği taşıyıcının geni aktaramayacağını sanan öğrencinin seçimidir.")
# 32
t(tip="gorus_degerlendirme",kalip="bağlam",z="zor",
k="Kuzen olan bir çiftin ilk çocukları sağlıklı doğuyor. Aile büyükleri durumu yorumluyor.\nNecla Hanım: \"İlk çocuk sağlıklı doğduğuna göre bu çift hastalık genini taşımıyordur.\"\nTarık Bey: \"Çift taşıyıcı olsa bile her çocuğun sağlıklı doğma olasılığı yüksektir; ilk çocuğun sağlıklı olması taşıyıcı olmadıklarını göstermez.\"\nSevim Hanım: \"Çift taşıyıcıysa ve ilk çocuk sağlıklı doğduysa ikinci çocuğun hasta doğma olasılığı artık daha yüksektir.\"\n\n**Aile büyüklerinden hangisinin yorumu bilimsel olarak doğrudur?**",
s=["Yalnız Tarık Bey","Yalnız Necla Hanım","Tarık Bey ve Sevim Hanım","Necla Hanım ve Sevim Hanım"],
cel=[None,"İki taşıyıcının çocuğu 3/4 olasılıkla sağlıklı doğar; sağlıklı bir çocuk taşıyıcılığı dışlamaz.",
     "Her doğum bağımsızdır; ilk çocuğun sağlıklı olması ikincisinin olasılığını değiştirmez.",
     "İki yorum da yanlıştır: sağlıklı çocuk taşıyıcılığı dışlamaz ve olasılık doğumdan doğuma değişmez."],
coz="İki eş de taşıyıcı (Aa) olsa bile her çocuğun hasta olma olasılığı 1/4, sağlıklı olma olasılığı 3/4'tür. Bu yüzden ilk çocuğun sağlıklı doğması eşlerin taşıyıcı olmadığını kanıtlamaz; Tarık Bey haklıdır. Her döllenme birbirinden bağımsız olduğu için ikinci çocuğun hasta olma olasılığı yine 1/4'tür; Sevim Hanım'ın \"sıra hastaya geldi\" düşüncesi yanlıştır.")
# 33
_p23=gruplu(["1. hastane","2. hastane","3. hastane"],[[11,9,14],[5,4,6]],["Ebeveynleri akraba","Ebeveynleri akraba değil"],"Hasta bebek sayısı",renk=("#ef9a9a","#90caf9"),ylim=17,gen=(5.4,3))
CIZ["P23"]=(lambda ax:(_p23[0](ax),ax.set_yticks(range(0,17,4))),_p23[1])
t(tip="hipotez_sinama",kalip="grafikli",z="zor",g="P23",
k="Bir öğrenci \"Çekinik kalıtsal hastalıklar yalnız akraba evliliklerinden doğan bebeklerde görülür.\" hipotezini sınamak için üç hastanenin bir yıllık kayıtlarını grafikte topluyor.\n\n**Grafikteki kayıtlar öğrencinin hipotezi için ne gösterir?**",
s=["Hipotezi çürütür; çünkü üç hastanede de ebeveynleri akraba olmayan hasta bebekler vardır.",
   "Hipotezi destekler; çünkü üç hastanede de hasta bebeklerin çoğunun ebeveynleri akrabadır.",
   "Hipotezi destekler; çünkü 3. hastanede akraba ebeveynlerin hasta bebeği sayısı en fazladır.",
   "Hipotez hakkında bilgi vermez; çünkü hastanelerdeki bebek sayıları birbirinden farklıdır."],
cel=[None,"Hasta bebeklerin çoğunun akraba ebeveynlerden doğması \"yalnız\" ifadesini desteklemez; akraba olmayan ebeveynlerin de hasta bebekleri vardır.",
     "Hastaneler arasındaki fark hipotezdeki \"yalnız\" ifadesini sınamaz.",
     "Hipotezi çürütmek için akraba olmayan ebeveynlerden tek bir hasta bebek doğmuş olması yeterlidir; grafikte bu açıkça görülür."],
coz="Hipotez çekinik hastalıkların \"yalnız\" akraba evliliklerinden doğan bebeklerde görüleceğini ileri sürer. Grafikte ebeveynleri akraba olmayan hasta bebek sayıları 1. hastanede 5, 2. hastanede 4, 3. hastanede 6'dır; bu kayıtlar hipotezi çürütür. Akraba ebeveynlerin bebeklerinde hasta sayısının daha fazla olması riskin arttığını gösterir ama \"yalnız\" yargısını kurtarmaz; B seçeneği bu farkı gözden kaçırır.")
# 34
GEM["P24"]=("""Four panels side by side, each a simple scene in a Turkish family health centre, flat textbook style. Panel 1: a doctor at a desk explains something to a young couple, pointing to two printed result sheets in front of them (sheets without readable text). Panel 2: a nurse draws a blood sample from the arm of a young woman while her fiancé sits next to her. Panel 3: the same young couple sitting together on a bench at home, calmly talking and making a decision, holding hands. Panel 4: a laboratory technician places small blood tubes into a testing machine. Same couple appearance in panels 1, 2 and 3. No text, no numbers, no logos.""",["K","L","M","N"])
t(tip="surec_siralama",kalip="görselli",z="kolay",g="P24",
k="Evlenmeye hazırlanan Burak ve Aylin, evlilik öncesi tarama sürecini anlatan bir broşür inceliyor. Broşürdeki resimler karışık sırayla dizilmiştir.\n\n**Broşürdeki resimlerin sürecin doğru sırasına göre dizilişi aşağıdakilerden hangisidir?**",
s=["L, N, K, M","N, L, K, M","L, K, N, M","K, L, N, M"],
cel=[None,"Kan örneği alınmadan laboratuvarda inceleme yapılamaz; L, N'den önce gelir.",
     "Doktor sonuçları ancak laboratuvar incelemesinden sonra açıklayabilir; N, K'den önce gelir.",
     "Sonuçların açıklanması süreçteki ilk adım olamaz; önce kan örneği alınıp incelenir."],
coz="Tarama sürecinde önce çiftten kan örneği alınır (L), örnekler laboratuvarda incelenir (N), doktor sonuçları çifte açıklayıp gerekirse genetik danışmanlık verir (K) ve çift aldığı bilgiye göre bilinçli bir karar verir (M). B seçeneği laboratuvar incelemesini örnek alınmadan önceye koymuştur.")
# 35
GEM["P25"]=("""One panel, close-up in a maternity ward: a nurse wearing gloves gently holds the foot of a newborn baby lying in a hospital crib and collects a few drops of blood from the baby's heel onto a small card with four empty printed circles (circles only, no writing). The mother sits beside the crib watching calmly. Clean, calm hospital setting. No text, no numbers, no logos.""",[])
t(tip="neden_sonuc",kalip="görselli",z="kolay",g="P25",
k="Türkiye'de doğumdan kısa süre sonra bebeklerin topuğundan birkaç damla kan alınır. Bu kanla, fenilketonüri gibi çekinik genle aktarılan bazı kalıtsal hastalıklar araştırılır. Fenilketonüri erken fark edilirse uygun beslenmeyle bebeğin zarar görmesi önlenebilir.\n\n**Hemşirenin yaptığı uygulamanın amacı aşağıdakilerden hangisidir?**",
s=["Bazı kalıtsal hastalıkları belirtiler ortaya çıkmadan erken fark edip önlem alınmasını sağlamak",
   "Bebeğin taşıdığı hastalık genlerini değiştirerek hastalığı tamamen ortadan kaldırmak",
   "Bebeğin anne ve babasının akraba olup olmadığını belirlemek",
   "Bebeği mikroplarla bulaşan kalıtsal hastalıklara karşı aşılamak"],
cel=[None,"Topuk kanı testi genleri değiştirmez; yalnız hastalığın varlığını ortaya koyar.",
     "Test ebeveynlerin akrabalık durumunu belirlemez; bebeğin kanında hastalığa ait bulguları araştırır.",
     "Kalıtsal hastalıklar mikropla bulaşmaz ve test bir aşı uygulaması değildir."],
coz="Resimde hemşire yenidoğanın topuğundan aldığı kan damlalarını test kartına aktarmaktadır. Bu tarama, fenilketonüri gibi çekinik kalıtsal hastalıkları bebek henüz belirti göstermeden ortaya çıkarır; böylece beslenme gibi önlemlerle zarar engellenir. Çekinik hastalıkların akraba evliliklerinde daha sık görülmesi, bu taramanın önemini artırır. B seçeneği, erken tanıyı genlerin değiştirilmesiyle karıştıran öğrencinin seçimidir.")
# 36
t(tip="onculu",kalip="öncüllü",z="orta",kurgu="KG5",
k="Kuzen olan Bahar ile Cihan evlidir. Çekinik bir hastalık bakımından Bahar'ın taşıyıcı (Aa), Cihan'ın hasta (aa) olduğu biliniyor. Çocuk sahibi olmayı düşünen çift, danışmandan şu bilgileri alıyor:\n\nI. Çocuklarınızın hepsi en az bir hastalık geni taşır.\nII. Her çocuğunuzun hasta olma olasılığı 1/2'dir.\nIII. Aynı genotiplere sahip olup akraba olmasaydınız da bu olasılık değişmezdi.\n\n**Danışmanın çifte verdiği bilgilerden hangileri doğrudur?**",
s=ONC2,sira=True,dogru="I, II ve III",
cel=["I de doğrudur; Cihan her çocuğuna a verir. III de doğrudur; olasılığı eşlerin genotipleri belirler.",
     "II de doğrudur; Bahar gametlerinin yarısıyla a aktardığı için çocukların yarısının aa olması beklenir.",
     "I de doğrudur; aa genotipli Cihan'ın her gametinde a geni bulunur, bu nedenle her çocuk en az bir a alır.",None],
coz="Cihan aa olduğundan her çocuğuna a geni aktarır (I doğru). Bahar'ın gametlerinin yarısı A, yarısı a taşır; Aa × aa çaprazlamasında çocukların Aa ya da aa olma olasılığı 1/2'dir (II doğru). Genotipler bilindikten sonra olasılığı eşlerin akraba olması değil, genotipleri belirler (III doğru). Akraba evliliği, iki eşin de aynı çekinik geni taşıma olasılığını artırdığı için risklidir.")
# 37
t(tip="hata_bulma",kalip="bağlam",z="zor",
k="Ödevinde akraba evliliğinin riskini açıklayan Kerim, düşüncelerini dört adımda yazıyor.\n1. adım: Kuzenler ortak dede ve nineden genler alır.\n2. adım: Dede çekinik bir hastalık geninin taşıyıcısıysa iki kuzen de bu geni kesinlikle taşır.\n3. adım: İki kuzen de taşıyıcıysa çocuklarının hasta olma olasılığı 1/4'tür.\n4. adım: Bu nedenle kuzen evliliklerinde çekinik hastalık görülme olasılığı artar.\n\n**Kerim'in yazdığı adımlardan hangisi hatalıdır?**",
s=["2. adım","1. adım","3. adım","4. adım"],
cel=[None,"Kuzenlerin ortak ataları vardır ve genlerinin bir kısmını bu atalardan alırlar; adım doğrudur.",
     "İki taşıyıcının (Aa × Aa) çocuğunun aa olma olasılığı 1/4'tür; adım doğrudur.",
     "Kuzenlerin aynı geni taşıma olasılığının yüksek olması riski artırır; adım doğrudur."],
coz="Taşıyıcı bir dede (Aa) her çocuğuna a genini 1/2 olasılıkla aktarır; bu gen torunlara da yine olasılıkla geçer. Bu nedenle iki kuzenin de geni \"kesinlikle\" taşıdığı söylenemez; 2. adım hatalıdır. Doğrusu, kuzenlerin bu geni taşıma olasılığının akraba olmayan kişilere göre yüksek olmasıdır. Diğer adımlar bilimsel olarak doğrudur.")
# 38
t(tip="varsayim",kalip="bağlam",z="orta",
k="Kuzen olan Rana ve Tolga evlenmeden önce tarama testi yaptırıyor. Testte Rana'nın çekinik bir hastalık bakımından taşıyıcı (Aa) olduğu belirleniyor. Tolga'nın sonucu henüz çıkmamıştır.\n\n**Tolga'nın sonucu AA çıksaydı, bu çiftin çocukları için aşağıdakilerden hangisi söylenebilirdi?**",
s=["Çocuklarının hiçbiri hasta olmaz ama yaklaşık yarısı taşıyıcı olabilir.",
   "Çocuklarının dörtte biri hasta olur; çünkü eşler kuzendir.",
   "Çocuklarının hiçbiri hastalık genini taşımaz.",
   "Çocuklarının yarısı hasta, yarısı sağlıklı olur."],
cel=[None,"Hasta çocuk için iki eşten de a gelmesi gerekir; akraba olmak bunu tek başına sağlamaz.",
     "Rana a genini çocuklarının yaklaşık yarısına aktarabilir; bu çocuklar taşıyıcı olur.",
     "Tolga her çocuğa A verdiği için aa genotipli, yani hasta çocuk oluşamaz."],
coz="Tolga AA olsaydı her çocuğa A geni verirdi; hiçbir çocuk aa olamaz, dolayısıyla hasta çocuk doğmaz. Rana (Aa) ise gametlerinin yarısıyla a aktarır; çocukların yaklaşık yarısı Aa, yani taşıyıcı olur. Bu varsayım, akraba evliliğindeki riskin eşlerin taşıdığı genlere bağlı olduğunu gösterir; B seçeneği riski yalnız akrabalığa bağlayan öğrencinin seçimidir.")
# 39
CIZ["P26"]=punnett(["A","a"],["A","a"],[["AA","Aa"],["Aa","aa"]],ust_et="Babanın üreme hücreleri",sol_et="Annenin üreme hücreleri",vurgu=((1,1),))
t(tip="veri_yorumlama",kalip="görselli",z="zor",g="P26",
k="Genetik danışman, taşıyıcı olduğu belirlenen kuzen bir çifte çaprazlama tablosunu gösteriyor. Tabloda sarı renkli hücre hasta çocuğu göstermektedir. Çiftin sağlıklı görünen bir çocuğu, ileride kendisinin de taşıyıcı olup olmadığını merak ediyor.\n\n**Danışmanın tablosuna göre bu çiftin sağlıklı görünen bir çocuğunun taşıyıcı olma olasılığı kaçtır?**",
s=["2/3","1/2","3/4","1/4"],
cel=[None,"1/2, bütün çocuklar içinde taşıyıcıların oranıdır; soru yalnız sağlıklı görünen çocukları sormaktadır.",
     "3/4, çocukların sağlıklı görünme olasılığıdır.",
     "1/4, hasta çocuk olasılığıdır; hasta olmadığı bilinen çocuk için geçerli değildir."],
coz="Tablodaki dört hücreden aa olan sarı hücre hasta çocuğu gösterir. Çocuğun sağlıklı göründüğü bilindiğine göre olasılıklar yalnız kalan üç hücre (AA, Aa, Aa) arasından değerlendirilir. Bu üç hücreden ikisi taşıyıcı olduğundan olasılık 2/3'tür. 1/2 seçeneği, hasta hücreyi de hesaba katan öğrencinin seçimidir.")
# 40
CIZ["P27"]=gen_kromozom([("Anne","A","a"),("Baba","A","a"),("1. çocuk","A","A"),("2. çocuk","A","a"),("3. çocuk","a","a")],gen=(6,2.3))
t(tip="deney_yorumlama",kalip="görselli",z="kolay",g="P27",
k="Bir genetik laboratuvarı, çekinik bir hastalık bakımından bir anne, baba ve üç çocuklarının genlerini inceleyip sonuçları kromozom modeliyle gösteriyor. Kırmızı bant hastalık genini (a), yeşil bant sağlıklı geni (A) gösterir.\n\n**Laboratuvarın modeline göre çocuklardan hangisi hastadır ve hangisi taşıyıcıdır?**",
s=["Hasta: 3. çocuk; Taşıyıcı: 2. çocuk","Hasta: 2. çocuk; Taşıyıcı: 3. çocuk","Hasta: 3. çocuk; Taşıyıcı: 1. çocuk","Hasta: yok; Taşıyıcı: 2. ve 3. çocuk"],
cel=[None,"2. çocukta bir sağlıklı gen bulunduğu için hastalık görülmez; iki a geni taşıyan 3. çocuktur.",
     "1. çocuk iki A geni taşır; hastalık genini taşımadığı için taşıyıcı değildir.",
     "3. çocukta iki a geni vardır; çekinik hastalık iki a geni bulunduğunda ortaya çıkar."],
coz="Modelde 3. çocuğun iki kromozomunda da kırmızı bant (a) vardır; genotipi aa olduğundan bu çocuk hastadır. 2. çocukta bir yeşil, bir kırmızı bant vardır (Aa); bu çocuk geni taşır ama hastalığı göstermez, yani taşıyıcıdır. 1. çocuk AA'dır. Anne ve baba Aa olduğundan çocuklarda üç farklı genotip ortaya çıkabilmiştir.")
# 41
CIZ["P28"]=soyagaci({1:(0,2,"E","S","1"),2:(1.5,2,"K","S","2"),3:(3.5,2,"E","S","3"),4:(5.0,2,"K","S","4"),
   5:(.2,0,"E","H","5"),6:(1.4,0,"K","S","6"),7:(3.0,0,"E","S","7"),8:(4.3,0,"K","H","8")},
   [(1,2,False),(3,4,False),(6,7,True)],[(0,[5,6]),(1,[7,8])],lejant="kisa",gen=(5.8,2.6))
t(tip="gorus_degerlendirme",kalip="görselli",z="orta",g="P28",
k="Bir tıp öğrencisi, kardeşleri aynı çekinik hastalığa sahip olan iki kuzenin evliliğini soy ağacında gösteriyor. Soy ağacındaki 6 ve 7 numaralı bireyler kuzendir; hastalık bakımından testleri henüz yapılmamıştır.\nZehra: \"6 ve 7'nin anne ve babalarının hepsi bu hastalığın taşıyıcısıdır.\"\nLevent: \"6 ve 7 sağlıklı göründüğüne göre ikisi de kesinlikle AA'dır.\"\nMerve: \"6 ve 7'nin taşıyıcı olma olasılığı vardır; evlenmeden önce test yaptırmaları uygundur.\"\n\n**Soy ağacına göre hangi öğrencilerin görüşü doğrudur?**",
s=["Zehra ve Merve","Yalnız Merve","Levent ve Merve","Yalnız Zehra"],
cel=[None,"Zehra da haklıdır; 5 ve 8 numaralı hasta bireyler, anne ve babalarının ikisinden de a almıştır.",
     "Sağlıklı görünen bir birey taşıyıcı olabilir; Levent'in \"kesinlikle\" yargısı yanlıştır.",
     "Merve de haklıdır; 6 ve 7'nin taşıyıcılık durumu bilinmemektedir ve test önerisi uygundur."],
coz="Soy ağacında 5 numaralı birey 1 ve 2'nin, 8 numaralı birey 3 ve 4'ün hasta çocuğudur. Hasta (aa) bir çocuğun iki ebeveyni de a taşıdığından 1, 2, 3 ve 4 numaralı bireylerin hepsi taşıyıcıdır; Zehra haklıdır. Bu nedenle 6 ve 7 sağlıklı görünse de taşıyıcı olabilir; test yaptırmaları uygundur (Merve haklı). Levent, sağlıklı görünüşün genotipi kesin olarak gösterdiğini sanmıştır.")
# 42

t(tip="karar",kalip="uzun şıklı",z="zor",kurgu="KG9",
k="Kuzen olan Derya ile Onat evlenmeyi planlıyor. Onat'ın çekinik bir genle aktarılan kistik fibrozis bakımından taşıyıcı olduğu belirlenmiştir. Derya henüz test yaptırmamıştır. Danışman, çiftin çocuklarında bu hastalığın görülmeyeceğini söyleyebilmek için kesin bir bilgi arıyor.\n\n**Danışmanın bu sonuca ulaşması için hangi bilgi tek başına yeterlidir?**",
s=["Derya'nın anne ve babasının ikisinin de AA genotipli olması",
   "Derya'nın anne ve babasının ikisinin de sağlıklı görünmesi",
   "Derya'nın bugüne kadar hastalık belirtisi göstermemesi",
   "Derya'nın kardeşlerinden birinin AA genotipli olması"],
cel=[None,"Sağlıklı görünen kişiler taşıyıcı olabilir; anne ya da baba Aa ise Derya bu geni almış olabilir.",
     "Belirti göstermemek AA olmayı kanıtlamaz; taşıyıcılar da hastalık belirtisi göstermez.",
     "Taşıyıcı bir ebeveynin çocuklarından biri AA, diğeri Aa olabilir; kardeşin genotipi Derya'nınkini kesinleştirmez."],
coz="Çocuğun hasta olması için Onat'tan da Derya'dan da a geni alması gerekir. Derya'nın anne ve babası AA ise Derya her ikisinden de A almıştır; genotipi AA'dır ve çocuklarına a aktaramaz. Bu durumda çocuklar taşıyıcı olabilir ama hasta olmaz. Diğer üç bilgide Derya'nın Aa olma olasılığı sürer; çünkü taşıyıcılar sağlıklı görünür ve kardeşlerin genotipleri farklı olabilir.")
# 43

def _form():
    def fn(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6.4); ax.axis("off")
        ax.add_patch(mp.Rectangle((.3,.2),9.4,6,fc="#fafafa",ec="#455a64",lw=1.5)); ax.add_patch(mp.Rectangle((.3,5.3),9.4,.9,fc="#cfd8dc",ec="#455a64",lw=1.5))
        ax.text(5,5.75,"Ön görüşme formu",ha="center",va="center",fontsize=10.5,weight="bold")
        for i,m in enumerate(("Eşler arasında kan bağı olup olmadığı","Ailelerde çekinik hastalık görülüp görülmediği","Eşlerin daha önce geçirdiği bulaşıcı hastalıklar","Eşlerin taşıyıcılık testi sonuçları")):
            y=4.6-i*1.15; ax.add_patch(mp.Circle((1.05,y),.33,fc="#fff9c4",ec="#555",lw=1)); ax.text(1.05,y,str(i+1),ha="center",va="center",fontsize=10,weight="bold"); ax.text(1.75,y,m,va="center",fontsize=9.5)
            if i<3: ax.plot([.6,9.4],[y-.57]*2,c="#b0bec5",lw=.8)
    return (fn,(5.2,2.9))
CIZ["P72"]=_form()
t(tip="olumsuz_kok",kalip="görselli",z="kolay",g="P72",kurgu="KG9",islev="Öğrenci formdaki dört bilgi başlığını yalnız görselden alır.",
k="Bir genetik danışmanlık merkezi, evlenecek çiftlerin çocuklarında çekinik kalıtsal bir hastalık görülme riskini değerlendirmek için kısa bir ön görüşme formu hazırlıyor. Merkez, formda yalnız bu amaca hizmet eden bilgilerin kalmasını istiyor.\n\n**Merkezin amacına göre formda bulunması <u>gerekmeyen</u> bilgi hangisidir?**",
s=["3. bilgi","1. bilgi","2. bilgi","4. bilgi"],
cel=[None,"Kan bağı olan eşlerin ortak atadan aynı çekinik geni alma olasılığı yüksektir; bu bilgi gereklidir.",
     "Ailede çekinik hastalık görülmesi, eşlerin bu geni taşıyabileceğini gösterir; bu bilgi gereklidir.",
     "Test sonuçları eşlerin genotipini gösterir; çocuklardaki olasılık bu bilgiyle hesaplanır."],
coz="Çekinik kalıtsal bir hastalığın çocukta görülmesi, iki eşten de aynı hastalık geninin gelmesine bağlıdır. Kan bağı, aile öyküsü ve taşıyıcılık testi eşlerin bu geni taşıma durumu hakkında bilgi verir. Bulaşıcı hastalıklar ise mikroplardan kaynaklanır; geçirilmiş olmaları eşlerin çekinik hastalık geni taşıdığını göstermez. Bu nedenle 3. bilgi bu değerlendirme için gerekli değildir.")
# 44
def _paralar():
    def f(ax):
        for k,(ad,x0) in enumerate((("Annenin parası",0),("Babanın parası",5.2))):
            for j,(yuz,c) in enumerate((("A","#90caf9"),("a","#37474f"))):
                x=x0+j*2.2
                ax.add_patch(mp.Circle((x+1,1.2),.85,fc="#ffe082",ec="#8d6e63",lw=2)); ax.add_patch(mp.Circle((x+1,1.2),.6,fc=c,ec="#8d6e63",lw=1))
                ax.text(x+1,1.2,yuz,ha="center",va="center",fontsize=16,weight="bold",color="white" if yuz=="a" else "#0d47a1")
                ax.text(x+1,.12,"1. yüz" if j==0 else "2. yüz",ha="center",va="top",fontsize=9)
            ax.text(x0+2.1,2.4,ad,ha="center",fontsize=10,weight="bold")
        ax.set_xlim(-.2,9.8); ax.set_ylim(-.5,2.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5.4,2.0))
CIZ["P31"]=_paralar()
t(tip="model_benzetme",kalip="görselli",z="orta",g="P31",
k="Damla, taşıyıcı iki ebeveynin çocuklarında çekinik bir hastalığın görülme olasılığını iki madeni parayla modelliyor. Her paranın bir yüzü sağlıklı geni (A), diğer yüzü hastalık genini (a) temsil ediyor. İki parayı aynı anda atıp üstte kalan yüzleri yazıyor.\n\n**Damla'nın paralarıyla yaptığı modelde iki paranın da a yüzü üstte gelirse bu neyi temsil eder ve böyle bir atışın olasılığı kaçtır?**",
s=["Hasta bir çocuğu temsil eder; olasılığı 1/4'tür.","Taşıyıcı bir çocuğu temsil eder; olasılığı 1/2'dir.",
   "Hasta bir çocuğu temsil eder; olasılığı 1/2'dir.","Sağlıklı bir çocuğu temsil eder; olasılığı 1/4'tür."],
cel=[None,"Taşıyıcı çocuk, paralardan birinin A, diğerinin a gelmesiyle temsil edilir.",
     "Her paranın a gelme olasılığı 1/2'dir; ikisinin birlikte a gelmesi 1/2 × 1/2 = 1/4'tür.",
     "İki a geni taşıyan çocuk çekinik hastalığı gösterir; sağlıklı değildir."],
coz="Modelde her para bir ebeveynin üreme hücresine geçen geni temsil eder; ebeveynler taşıyıcı olduğu için A ve a eşit olasılıklıdır. İki paranın da a gelmesi çocuğun aa, yani hasta olmasını temsil eder. Her paranın a gelme olasılığı 1/2 olduğundan ikisinin birlikte a gelme olasılığı 1/2 × 1/2 = 1/4'tür; bu, Aa × Aa çaprazlamasının sonucuyla aynıdır.")
# 45
t(tip="karsilastirma",kalip="bağlam",z="zor",
k="Tarama testlerinde iki çiftin de aynı çekinik hastalığın taşıyıcısı olduğu belirleniyor. 1. çiftteki eşler kuzendir, 2. çiftteki eşler arasında akrabalık yoktur. Bir öğrenci \"1. çiftin her çocuğunun hasta olma olasılığı 2. çiftinkinden yüksektir.\" diyor.\n\n**İki çiftin durumu karşılaştırıldığında aşağıdakilerden hangisi doğrudur?**",
s=["İki çiftte de her çocuğun hasta olma olasılığı 1/4'tür.",
   "1. çiftte her çocuğun hasta olma olasılığı 1/2, 2. çiftte 1/4'tür.",
   "1. çiftte her çocuğun hasta olma olasılığı 1/4, 2. çiftte sıfırdır.",
   "1. çiftin bütün çocukları hasta, 2. çiftin bütün çocukları taşıyıcı olur."],
cel=[None,"İki çiftin genotipi aynıdır (Aa × Aa); olasılık eşlerin akraba olup olmamasına göre değişmez.",
     "Akraba olmayan iki taşıyıcının da aa çocuğu olabilir.",
     "Aa × Aa çaprazlamasında çocukların yalnız bir kısmı hasta, bir kısmı taşıyıcı, bir kısmı AA olur."],
coz="İki çiftte de eşler taşıyıcıdır (Aa × Aa); her çocuğun hasta olma olasılığı iki çiftte de 1/4'tür. Akraba evliliğinin riski artırması, iki eşin de aynı geni taşıma olasılığının akrabalarda daha yüksek olmasından kaynaklanır; eşlerin taşıyıcı olduğu bilindikten sonra olasılık değişmez. Bu yüzden öğrencinin yargısı yanlıştır; B seçeneği bu yanılgının sayısal biçimidir.")
# 46

def _ciftler():
    def fn(ax):
        G=(("Akraba çiftler",{2,9,17,26,34},{0,5,12,15,20,23,31,36,39}),("Akraba olmayan çiftler",{21},{1,4,8,13,16,24,27,30,35,38}))
        for k,(b,iki,bir) in enumerate(G):
            x0=k*9.6; ax.text(x0+3.6,5.0,b,ha="center",fontsize=10,weight="bold")
            for i in range(40):
                r,c=divmod(i,8); x,y=x0+c*1.03,4-r*1.03
                for d,dolu in ((-.21,i in iki or i in bir),(.21,i in iki)): ax.add_patch(mp.Circle((x+d,y),.2,fc="#37474f" if dolu else "white",ec="#37474f",lw=1))
        for x,l,a in ((-.1,(0,0),"İki eş de taşıyıcı değil"),(6.0,(1,0),"Bir eş taşıyıcı"),(11.2,(1,1),"İki eş de taşıyıcı")):
            for d,v in zip((-.21,.21),l): ax.add_patch(mp.Circle((x+d,-1.35),.2,fc="#37474f" if v else "white",ec="#37474f",lw=1))
            ax.text(x+.6,-1.35,a,va="center",fontsize=9)
        ax.set_xlim(-.7,17.4); ax.set_ylim(-1.9,5.6); ax.set_aspect("equal"); ax.axis("off")
    return (fn,(6,2.7))
CIZ["P73"]=_ciftler()
t(tip="veri_yorumlama",kalip="görselli",z="kolay",g="P73",kurgu="KG7",islev="Öğrenci iki gruptaki çiftlerin taşıyıcılık durumunu yalnız görselden sayar.",
k="Bir tarama merkezi, çekinik bir hastalık için kırk akraba çift ile kırk akraba olmayan çifti test ediyor. Sonuçları, her çifti yan yana iki daireyle göstererek bir çizime dönüştürüyor. Veriler temsilîdir ve çiftlerde hasta birey bulunmamaktadır.\n\n**Merkezin çizimine göre çocuklarında bu hastalığın görülme olasılığı bulunan çift sayıları hangisidir?**",
s=["Akraba çiftlerde 5, akraba olmayan çiftlerde 1","Akraba çiftlerde 14, akraba olmayan çiftlerde 11","Akraba çiftlerde 9, akraba olmayan çiftlerde 10","Akraba çiftlerde 40, akraba olmayan çiftlerde 0"],
cel=[None,"Bir eşi taşıyıcı olan çiftler de sayılmıştır; bu çiftlerde diğer eş her çocuğa A verdiği için hasta çocuk oluşmaz.",
     "Bunlar yalnız bir eşi taşıyıcı olan çiftlerin sayısıdır; çocukları taşıyıcı olabilir ama hasta olamaz.",
     "Akraba olmak tek başına hastalığa yol açmaz; akraba olmayan bir çiftin de iki eşi taşıyıcıdır."],
coz="Çekinik hastalık, çocuk iki ebeveyninden de hastalık geni aldığında ortaya çıkar. Çiftlerde hasta birey olmadığına göre iki eşin de taşıyıcı olması gerekir. Çizimde iki dairesi de dolu olan çift sayısı akraba grubunda 5, diğer grupta 1'dir. Bir dairesi dolu çiftlerin çocukları en fazla taşıyıcı olur. Sonuç, akraba evliliğinin iki eşin aynı geni taşıma olasılığını artırdığını, riskin ise diğer çiftlerde de bulunabildiğini gösterir.")
# 47
t(tip="hipotez_sinama",kalip="bağlam",z="kolay",
k="Esma, \"Akraba evliliği yapan çiftlerin bütün çocukları kalıtsal bir hastalıkla doğar.\" diye düşünüyor. Komşusu olan kuzen bir çiftin dört çocuğunun da sağlıklı olduğunu ve yapılan testlerde hiçbirinin hastalık göstermediğini öğreniyor.\n\n**Esma'nın öğrendiği bilgi, onun düşüncesi için ne gösterir?**",
s=["Düşüncesini çürütür; çünkü kuzen bir çiftin sağlıklı çocukları vardır.",
   "Düşüncesini destekler; çünkü çocuklar ileride hastalanabilir.",
   "Düşüncesini destekler; çünkü bu çift akraba evliliği yapmıştır.",
   "Düşüncesi hakkında bilgi vermez; çünkü kalıtsal hastalıklar yalnız erkek çocuklarda görülür."],
cel=[None,"Testler çocukların hastalık göstermediğini ortaya koymuştur; bu bilgi düşünceyi desteklemez.",
     "Çiftin akraba olması tek başına düşünceyi desteklemez; düşünce \"bütün çocukların hasta doğacağını\" ileri sürer.",
     "Çekinik kalıtsal hastalıklar kız ve erkek çocuklarda görülebilir."],
coz="Esma'nın düşüncesi \"bütün çocukların\" hasta doğacağını ileri sürer; bunu çürütmek için akraba evliliği yapan bir çiftin sağlıklı tek bir çocuğu bile yeterlidir. Kuzen çiftin dört çocuğunun da sağlıklı olması bu düşünceyi çürütür. Akraba evliliği hastalık olasılığını artırır ama her çocuğun hasta doğacağı anlamına gelmez; eşler taşıyıcı değilse hiçbir çocuk hasta olmaz.")
# 48

GEM["P70"]=("""Two panels side by side with a thin white gap, realistic textbook illustration style, same viewing distance and same soft daylight in both panels. Left panel: a herd of exactly ten deer of the same species standing on a wide mainland meadow, all ten clearly visible and not overlapping, every one of them with BROWN fur. Right panel: a herd of exactly ten deer of the same species standing on a small rocky green island surrounded by sea, all ten clearly visible and not overlapping; seven have BROWN fur and exactly three have completely WHITE fur. All deer look equally healthy and similar in size. Do not show mating, newborns, maps, arrows, genes, DNA or any sign that hints at the cause of the white fur. No people, no text, no numbers, no letters.""",["Ana kara","Ada"])
t(tip="deney_yorumlama",kalip="görselli",z="orta",g="P70",kurgu="KG12",islev="Öğrenci iki sürüdeki beyaz tüylü geyik sayısını yalnız görselden alır.",
k="Küçük bir adaya yıllar önce ana karadan birkaç geyik getirilmiştir. O zamandan beri adaya yeni geyik gelmemiş, sürü yalnız kendi içinde çoğalmıştır. Bu geyiklerde beyaz tüy rengi çekinik bir genle aktarılır. Bir öğrenci, iki yerdeki sürülerin fotoğraflarını insanlardaki akraba evliliklerini anlatmak için kullanıyor.\n\n**Öğrencinin fotoğraflarındaki iki sürü arasındaki farkın en olası nedeni aşağıdakilerden hangisidir?**",
s=["Adada yakın akrabaların eşleşmesiyle aynı çekinik genin yavrularda bir araya gelme olasılığının artması",
   "Adadaki yaşam koşullarının kahverengi tüy genini kuşaktan kuşağa beyaz tüy genine dönüştürmesi",
   "Adadaki geyiklerde beyaz tüy geninin zamanla kahverengi tüy genine baskın duruma gelmesi",
   "Ana karadaki geyiklerin hiçbirinin beyaz tüy genini taşımaması ve yavrularına aktaramaması"],
cel=[None,"Çevre koşulları bir geni istenen başka bir gene dönüştürmez; beyaz tüy geni adaya gelen geyiklerde zaten bulunabilir.",
     "Bir genin baskın ya da çekinik olması sürünün yaşadığı yere göre değişmez; beyaz tüy geni adada da çekiniktir.",
     "Ana karadaki kahverengi geyikler geni belirti vermeden taşıyabilir; fotoğraf taşıyıcı olmadıklarını göstermez."],
coz="Ana karadaki on geyiğin hepsi kahverengi, adadaki on geyiğin üçü beyazdır. Beyaz renk çekinik olduğundan yavrunun iki atadan da bu geni alması gerekir. Adada az sayıda geyik kendi içinde çoğaldığı için eşlerin ortak ataları vardır ve aynı çekinik geni taşıma olasılıkları yüksektir. İnsanlardaki akraba evliliklerinde de çekinik hastalık riski aynı nedenle artar. D seçeneği, kahverengi görünen geyiklerin taşıyıcı olamayacağını sanan yanılgıya dayanır.")
# 49
CIZ["P34"]=soyagaci({1:(0,2,"E","T","1"),2:(1.5,2,"K","T","2"),3:(3.3,2,"E","S","3"),4:(4.8,2,"K","H","4"),
   5:(.2,0,"E","H","5"),6:(1.4,0,"K","T","6"),7:(3.4,0,"E","T","7"),8:(4.6,0,"K","T","8"),9:(2.4,-2,"K","?","9")},
   [(1,2,False),(3,4,False),(6,7,False)],[(0,[5,6]),(1,[7,8]),(2,[9])],gen=(6,3.3))
t(tip="onculu",kalip="öncüllü",z="zor",g="P34",sira=True,dogru="I ve III",
k="Bir hastanenin genetik biriminde iki ailenin soy ağacı çiziliyor; 9 numaralı birey 6 ve 7 numaralı bireylerin doğacak çocuğunu göstermektedir. Hastalık çekinik bir genle aktarılır; taşıyıcılar testle belirlenmiştir.\n\nI. 7 ve 8 numaralı bireyler hastalık genini annelerinden almıştır.\nII. 6 ve 7 numaralı bireyler akraba olduğu için çocuklarında hastalık görülebilir.\nIII. 9 numaralı çocuğun hasta olma olasılığı 1/4'tür.\n\n**Soy ağacına göre yukarıdakilerden hangileri doğrudur?**",
s=ONC,
cel=["III de doğrudur; 6 ve 7 taşıyıcı olduğundan 9'un aa olma olasılığı 1/4'tür.",
    "II yanlıştır; 6 ile 7 arasında akraba evliliği çizgisi yoktur, risk ikisinin de taşıyıcı olmasından kaynaklanır.",None,
    "II yanlıştır; soy ağacında 6 ve 7 akraba olarak gösterilmemiştir."],
coz="7 ve 8 numaralı bireylerin babası 3 hastalık genini taşımaz (AA), annesi 4 ise hastadır (aa); bu yüzden 7 ve 8 a genini annelerinden almıştır (I doğru). 6 ile 7 arasındaki çizgi tektir; bu çift akraba değildir. Çocuklarında hastalık görülebilmesinin nedeni akrabalık değil, ikisinin de taşıyıcı olmasıdır (II yanlış). Aa × Aa olduğundan 9 numaralı çocuğun hasta olma olasılığı 1/4'tür (III doğru).")
# 50
CIZ["P35"]=soyagaci({1:(0,2,"E","S","1"),2:(1.5,2,"K","T","2"),3:(-.2,0,"K","S","3"),4:(.75,0,"E","H","4"),5:(1.7,0,"K","T","5")},
   [(1,2,False)],[(0,[3,4,5])],gen=(5.0,2.4))
t(tip="hata_bulma",kalip="görselli",z="orta",g="P35",
k="İlayda, bir ailedeki çekinik hastalığı soy ağacı olarak çiziyor ve 1 numaralı bireyi \"hastalık genini taşımayan sağlıklı erkek\" olarak gösteriyor. Öğretmeni, soy ağacında genetik bakımdan mümkün olmayan bir durum bulunduğunu söylüyor.\n\n**İlayda'nın soy ağacındaki hata aşağıdakilerden hangisidir?**",
s=["1 numaralı birey taşıyıcı değilse 4 numaralı çocuk hasta olamaz; 1 numaralı birey taşıyıcı olarak gösterilmelidir.",
   "2 numaralı birey taşıyıcı olduğu için bütün çocukları hasta gösterilmelidir.",
   "5 numaralı birey kız olduğu için taşıyıcı olamaz; sağlıklı gösterilmelidir.",
   "4 numaralı çocuk hasta olduğuna göre anne ve babası da hasta gösterilmelidir."],
cel=[None,"Taşıyıcı bir annenin çocuklarının yalnız bir kısmı a geni alır; ayrıca hasta olmak için babadan da a gelmesi gerekir.",
     "Taşıyıcılık cinsiyete bağlı değildir; kız çocuk da a geni taşıyabilir.",
     "Hasta bir çocuğun ebeveynleri taşıyıcı olabilir; hasta olmaları gerekmez."],
coz="4 numaralı çocuk hastadır (aa); bu çocuğun a genlerinden biri anneden, biri babadan gelmiş olmalıdır. Oysa 1 numaralı baba hastalık genini taşımayan birey (AA) olarak çizilmiştir; AA bir baba çocuğuna a veremez. Bu yüzden 1 numaralı bireyin taşıyıcı (Aa) olarak gösterilmesi gerekir. D seçeneği, hasta çocuğun ebeveynlerinin de hasta olması gerektiğini sanan öğrencinin seçimidir.")

# ===================== OYSS =====================
# O1 — deney/araştırma tasarlatan
o(tip="deney_tasarimi",z="orta",
k="Bir il sağlık müdürlüğü, akraba evliliklerinin çocuklarda çekinik kalıtsal hastalıkların görülme sıklığına etkisini araştırmak istiyor. Müdürlük, ildeki hastanelerin doğum ve tanı kayıtlarını kullanabilecektir.",
p=[("Bu araştırma için sınanabilir bir hipotez yazınız.","Örnek: Ebeveynleri akraba olan çocuklarda çekinik kalıtsal hastalık görülme sıklığı, ebeveynleri akraba olmayan çocuklara göre daha yüksektir.",2,
    "İki grubu karşılaştırmadan yalnız \"akraba evliliği hastalık yapar\" biçiminde yazılan hipotez 1 puan."),
   ("Araştırmanın bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: ebeveynlerin akraba olup olmaması. Bağımlı: çocuklarda çekinik kalıtsal hastalık görülme sıklığı. Kontrol: incelenen bölge ve dönem, grupların büyüklüğü, tanı yöntemi.",3,
    "Bağımsız ve bağımlı değişkeni doğru yazıp kontrol değişkeni yazmayan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
   ("Sonuçların güvenilir olması için grupların nasıl seçilmesi gerektiğini açıklayınız.","İki grup aynı bölgeden ve aynı dönemden, birbirine yakın sayıda aileden seçilmeli; hastalıkların tanısı iki grupta da aynı yöntemle konmalıdır.",2,
    "Gruplar için yalnız bir ölçüt (ör. yalnız sayı eşitliği) yazan cevap 1 puan.")])
# O2 — soy ağacı
CIZ["P36"]=soyagaci({1:(0,4,"E","S","1"),2:(1.5,4,"K","S","2"),3:(-.7,2,"K","S","3"),4:(.75,2,"E","S","4"),5:(2.2,2,"K","S","5"),6:(3.6,2,"E","S","6"),
   7:(.75,0,"E","S","7"),8:(2.2,0,"K","S","8"),9:(.75,-2,"E","H","9"),10:(2.2,-2,"K","S","10")},
   [(1,2,False),(3,4,False),(5,6,False),(7,8,True)],[(0,[4,5]),(1,[7]),(2,[8]),(3,[9,10])],lejant="kisa",gen=(5.8,4.0))
o(tip="deney_yorumlama",z="zor",g="P36",
k="Bir ailede çekinik bir hastalık ilk kez 9 numaralı bireyde ortaya çıkıyor. Genetik danışman ailenin dört kuşağını soy ağacına işliyor; taşıyıcılık testleri henüz yapılmamıştır. A sağlıklı gen, a hastalık genidir.",
p=[("Soy ağacında akraba evliliği yapan bireyleri ve aralarındaki akrabalık ilişkisini yazınız.","7 ve 8 numaralı bireyler; kuzendirler (7'nin babası 4 ile 8'in annesi 5 kardeştir).",2,
    "Bireyleri doğru belirleyip akrabalık ilişkisini açıklamayan cevap 1 puan."),
   ("7 ve 8 numaralı bireylerin genotiplerini gerekçesiyle yazınız.","İkisi de Aa'dır. 9 numaralı çocuk hasta (aa) olduğuna göre a genlerinden birini babası 7'den, birini annesi 8'den almıştır; 7 ve 8 hasta olmadığı için taşıyıcıdır.",3,
    "Genotipleri doğru yazıp gerekçede yalnız \"hasta değiller\" diyen cevap 2 puan; yalnız birinin genotipini doğru yazan cevap 1 puan."),
   ("Ailede daha önce hiç hasta görülmemesine rağmen hastalık genlerinin 7 ve 8'e nereden gelmiş olabileceğini açıklayınız.","Gen büyük olasılıkla ortak ataları olan 1 ya da 2 numaralı bireyden 4 ve 5'e, onlardan da 7 ve 8'e geçmiştir. Taşıyıcılar hastalık göstermediği için gen kuşaklar boyunca fark edilmemiştir.",2,
    "Genin ortak atadan geldiğini söyleyip taşıyıcıların belirti göstermediğini açıklamayan cevap 1 puan.")])
# O3 — grafik
CIZ["P37"]=gruplu(["Talasemi","Fenilketonüri","Albinizm"],[[4,2,1],[12,7,3]],["Ebeveynleri akraba değil","Ebeveynleri kuzen"],"Hasta bebek (her 10 000 doğumda)",renk=("#90caf9","#ef9a9a"),ylim=15,gen=(5.6,3.1))
o(tip="veri_yorumlama",z="orta",g="P37",
k="Bir araştırma raporunda, çekinik genle aktarılan üç kalıtsal hastalığın ebeveynleri kuzen olan ve akraba olmayan bebeklerdeki görülme sıklıkları temsilî verilerle grafikte gösterilmiştir.",
p=[("Grafikteki üç hastalık için ortak olan sonucu yazınız.","Üç hastalık da ebeveynleri kuzen olan bebeklerde, ebeveynleri akraba olmayanlara göre daha sık görülmektedir.",2,
    "Tek bir hastalık üzerinden sonuç yazan cevap 1 puan."),
   ("Talasemi için ebeveynleri kuzen olan bebeklerdeki sıklık, akraba olmayanlardakinin kaç katıdır? İşleminizi gösteriniz.","3 katıdır; 12 / 4 = 3.",2,
    "Sonucu işlemsiz veren ya da farkı (12 − 4 = 8) hesaplayan cevap 1 puan."),
   ("Bu üç hastalığın akraba evliliklerinde daha sık görülmesinin genetik nedenini açıklayınız.","Üç hastalık da çekinik genle aktarılır; hastalığın görülmesi için iki eşin de aynı geni taşıması gerekir. Kuzenler ortak atalarından aynı geni almış olabileceği için ikisinin de taşıyıcı olma olasılığı daha yüksektir.",3,
    "Çekinik genle aktarılmayı ya da ortak atadan aynı genin alınmasını tek başına açıklayan cevap 2 puan; yalnız \"akrabalar benzer genlere sahiptir\" diyen cevap 1 puan.")])
# O4 — talasemi
GEM["P38"]=("""One panel, a calm paediatric day-care room in a hospital. A school-age child sits comfortably in a reclining chair receiving a blood transfusion: a bag of dark red blood hangs on a drip stand and a thin tube runs to the child's arm. The child reads a picture book. The mother and father, both looking healthy, sit next to the child; a friendly nurse checks the drip. Gentle, reassuring atmosphere. No text, no numbers, no logos.""",[])
o(tip="neden_sonuc",z="orta",g="P38",
k="Talasemi (Akdeniz anemisi), çekinik bir genle (a) aktarılan kalıtsal bir kan hastalığıdır; hastaların bir kısmı düzenli kan nakline ihtiyaç duyar. Kuzen olan bir anne ile babanın çocuğu hastanede kan nakli alırken fotoğraflanıyor. Anne ve babada hastalık belirtisi yoktur.",
p=[("Fotoğraftaki anne, baba ve çocuğun talasemi bakımından genotiplerini gerekçesiyle yazınız.","Çocuk: aa (hastadır, kan nakli almaktadır). Anne ve baba: Aa; hasta olmadıkları hâlde çocuğa birer a geni aktarmışlardır, yani taşıyıcıdırlar.",3,
    "Üç genotipi doğru yazıp gerekçe yazmayan cevap 2 puan; yalnız çocuğun genotipini doğru yazan cevap 1 puan."),
   ("Anne ve babanın kuzen olmasının bu durumla ilişkisini açıklayınız.","Kuzenler ortak atalarından aynı çekinik geni almış olabilir; bu nedenle ikisinin de taşıyıcı olma olasılığı akraba olmayan iki kişiye göre daha yüksektir ve çocuğa iki a geni birden geçebilmiştir.",2,
    "Ortak atadan gelen aynı geni belirtmeden yalnız \"akraba evliliği riski artırır\" diyen cevap 1 puan."),
   ("Çiftin bir sonraki çocuğunun talasemi hastası olma olasılığı nedir? Kan nakli tedavisinin bu olasılığı değiştirip değiştirmediğini açıklayınız.","1/4'tür. Kan nakli hastanın belirtilerini hafifletir ama anne ve babanın genlerini değiştirmez; bu nedenle olasılık değişmez.",2,
    "Olasılığı doğru verip tedavinin genleri değiştirmediğini açıklamayan cevap 1 puan.")])
# O5 — tarama tablosu
CIZ["P39"]=tablo(["Yıl","Taranan çift","İki eşi de taşıyıcı\nçıkan çift","Bu çiftlerden\nakraba olanlar"],[["2022","2000","24","15"],["2023","2500","25","13"],["2024","3000","24","10"]],gen=(5.6,1.7))
o(tip="veri_yorumlama",z="zor",g="P39",
k="Bir ilin evlilik öncesi tarama merkezinin üç yıllık kayıtları temsilî verilerle tabloda özetlenmiştir.",
p=[("2022 ve 2024 yıllarında iki eşi de taşıyıcı çıkan çiftlerin taranan çiftlere oranını hesaplayıp karşılaştırınız.","2022: 24/2000 = %1,2; 2024: 24/3000 = %0,8. Oran 2024'te daha düşüktür.",3,
    "Bir yılın oranını doğru hesaplayıp diğerini yanlış hesaplayan cevap 2 puan; ham sayıları (24 ve 24) karşılaştırıp \"değişmemiştir\" diyen cevap 0 puan, oran kavramını kullanıp hesaplamayı tamamlamayan cevap 1 puan."),
   ("İki eşi de taşıyıcı çıkan çiftlerin içinde akraba olanların sayısındaki değişim, bu orandaki değişimle ilişkisini açıklayınız.","İki eşi de taşıyıcı çıkan çiftlerin içinde akraba olanların sayısı 15'ten 10'a düşmüştür. Akraba evliliklerinin azalması, iki eşin aynı geni taşıma olasılığını düşürdüğü için oranın azalmasına katkı sağlamış olabilir.",2,
    "Sayının azaldığını belirtip bunu iki eşin aynı geni taşıma olasılığıyla ilişkilendirmeyen cevap 1 puan."),
   ("Tarama merkezi iki eşi de taşıyıcı çıkan bir çifte ne önermelidir? Gerekçesiyle yazınız.","Genetik danışmanlık almalarını önermelidir; çünkü her çocuklarında hastalık görülme olasılığı 1/4'tür ve çiftin bu riski bilerek karar vermesi gerekir.",2,
    "Genetik danışmanlığı önerip olasılığı ya da gerekçeyi yazmayan cevap 1 puan.")])
# O6 — model

def _ada():
    def fn(ax):
        ax.set_xlim(-1.6,11.8); ax.set_ylim(-1.3,1.4); ax.axis("off")
        for i,(m,c) in enumerate((("Fırtınadan sonra\nyaklaşık 20 kişi\nhayatta kalıyor.","#e3f2fd"),("Kuşaklar boyunca\nevliliklerin çoğu\nada içinde yapılıyor.","#fff8e1"),("Bugün her 10 kişiden\nyaklaşık 1'inde hastalık\ngörülüyor.","#ffebee"))):
            _kt(ax,i*5.1,0,m,fc=c,ec="#546e7a",fs=9)
            if i<2: _ok(ax,(i*5.1+1.75,0),(i*5.1+3.1,0))
    return (fn,(6,1.5))
CIZ["P74"]=_ada()
o(tip="neden_sonuc",z="orta",g="P74",kurgu="KG17",islev="Öğrenci adadaki olayların akışını ve hastalığın görülme sıklığını yalnız görselden alır.",
k="Büyük Okyanus'taki Pingelap Adası'nda, renkleri hiç ayırt edememeye yol açan çekinik kalıtsal bir hastalık görülür. 18. yüzyılda yaşanan bir fırtınanın ardından adada olanlar şemada özetlenmiştir. Hayatta kalanlardan birinin bu hastalığın genini taşıdığı düşünülmektedir. Dünya genelinde hastalık yaklaşık 30 000 kişide 1 görülür.",
p=[("Hastalığın adada görülme sıklığının dünya genelindekinin yaklaşık kaç katı olduğunu hesaplayınız.","Adada 10 kişide 1, yani 30 000 kişide 3000 oranında görülür. Dünyada 30 000 kişide 1 görüldüğü için adadaki sıklık yaklaşık 3000 kattır.",2,
    "İki oranı aynı kişi sayısına çevirip bölme işleminde hata yapan cevap 1 puan."),
   ("Tek bir taşıyıcıdan gelen genin adada bu kadar çok kişide hastalığa yol açmasını şemadaki olaylardan yararlanarak açıklayınız.","Taşıyıcı, geni çocuklarının bir kısmına aktarmıştır. Ada nüfusu az olduğu ve evlilikler ada içinde yapıldığı için sonraki kuşaklarda eşlerin ortak ataları olmuş, iki eşin de aynı çekinik geni taşıma olasılığı artmıştır. Geni iki ebeveyninden de alan çocuklarda hastalık ortaya çıkmıştır.",3,
    "Eşlerin akraba olduğunu yazıp iki eşten de aynı çekinik genin gelmesi gerektiğini belirtmeyen cevap 2 puan; yalnız genin kuşaktan kuşağa geçtiğini yazan cevap 1 puan."),
   ("Adalıların bundan sonra çoğunlukla ada dışından kişilerle evlendiğini düşününüz. Hastalığın görülme sıklığında ve genin adadaki varlığında beklenen değişimi yazınız.","Ada dışından gelen eşlerin bu geni taşıma olasılığı düşük olduğundan hasta doğan çocukların oranı azalır. Gen ise yok olmaz; taşıyıcı bireylerle belirti göstermeden aktarılmayı sürdürebilir.",2,
    "Hastalığın azalacağını yazıp genin taşıyıcılarda bulunmaya devam edeceğini belirtmeyen cevap 1 puan.")])
# O7 — hata bulma
CIZ["P41"]=kartlar([("Yusuf'un afişi",["1. Akraba evliliği, hastalık genlerini oluşturur.","2. Taşıyıcı kişiler hastalığın belirtilerini gösterir.","3. Ailede hasta yoksa akraba evliliğinin riski yoktur."])],w=6.2,h=2.3,gen=(4.8,1.9),fs=9.5)
o(tip="hata_bulma",z="zor",g="P41",
k="Yusuf, okulun sağlık haftası için akraba evlilikleriyle ilgili bir afiş hazırlıyor. Fen bilimleri öğretmeni afişteki üç bilginin de bilimsel olarak hatalı olduğunu söylüyor.",
p=[("Afişteki 1. bilgiyi düzelterek yazınız.","Akraba evliliği hastalık geni oluşturmaz; ailede var olan çekinik bir genin iki eşte de bulunma ve çocuğa iki kopya olarak geçme olasılığını artırır.",2,
    "\"Gen oluşturmaz\" deyip akraba evliliğinin gerçek etkisini açıklamayan cevap 1 puan."),
   ("Afişteki 2. bilgiyi düzelterek yazınız.","Taşıyıcı (Aa) kişiler hastalığın belirtilerini göstermez; sağlıklı gen (A) çekinik hastalık geninin etkisini örter. Ancak hastalık genini çocuklarına aktarabilirler.",2,
    "Belirti göstermediklerini yazıp geni aktarabileceklerini belirtmeyen cevap 1 puan."),
   ("Afişteki 3. bilginin neden yanlış olduğunu bir örnekle açıklayınız.","Taşıyıcılar hasta olmadığı için çekinik gen kuşaklar boyunca fark edilmeden aktarılabilir. Örneğin hiç hasta görülmemiş bir ailede dede taşıyıcı olabilir ve gen iki torununa geçerse bu kuzenlerin evliliğinde hasta çocuk doğabilir.",3,
    "Taşıyıcıların gizli kalabileceğini söyleyip örnek vermeyen cevap 2 puan; yalnız \"risk vardır\" diyen cevap 1 puan.")])
# O8 — varsayım
CIZ["P42"]=gen_kromozom([("Elif","A","a"),("Kuzeni Can","A","a"),("Emre","A","A")])
o(tip="varsayim",z="orta",g="P42",
k="Elif ile kuzeni Can'ın ve Elif'le akrabalığı olmayan Emre'nin çekinik bir hastalıkla ilgili genleri, bir tarama sonucunda kromozom modeliyle gösteriliyor. Kırmızı bant hastalık genini (a), yeşil bant sağlıklı geni (A) gösterir.",
p=[("Elif, Can ile evlenirse çocuklarında hastalık görülme olasılığı nedir? Açıklayınız.","1/4'tür. Modelde Elif ve Can'ın ikisi de Aa'dır; her çocuğun iki eşten de a alma olasılığı 1/2 × 1/2 = 1/4'tür.",2,
    "Olasılığı doğru verip genotiplerden ya da hesaptan söz etmeyen cevap 1 puan."),
   ("Elif, Emre ile evlenseydi çocuklarında hastalık görülür müydü? Çocukların taşıyıcı olma olasılığını da yazınız.","Görülmezdi; Emre her çocuğa A verir, hiçbir çocuk aa olamaz. Çocukların taşıyıcı (Aa) olma olasılığı 1/2'dir.",3,
    "Hastalığın görülmeyeceğini doğru gerekçeyle yazıp taşıyıcı olasılığını vermeyen cevap 2 puan; yalnız \"görülmez\" diyen cevap 1 puan."),
   ("Emre de taşıyıcı çıksaydı, Elif'in Can ya da Emre ile evlenmesi arasında çocuklarda hastalık görülme olasılığı bakımından fark olur muydu? Açıklayınız.","Fark olmazdı; iki durumda da Aa × Aa çaprazlaması olur ve olasılık 1/4'tür. Akrabalık riski, eşlerin aynı geni taşıma olasılığını artırarak yükseltir; genotipler bilindiğinde olasılık akrabalığa bağlı değildir.",2,
    "\"Fark olmaz\" deyip gerekçe olarak iki çaprazlamanın aynı olduğunu belirtmeyen cevap 1 puan.")])
# O9 — görüş değerlendirme
o(tip="gorus_degerlendirme",z="kolay",
k="Bir sınıf tartışmasında öğrenciler akraba evliliğinin sonuçlarını konuşuyor.\nNisa: \"Kuzenim de ben de çok sağlıklıyız; evlenirsek çocuklarımızda kalıtsal hastalık olmaz.\"\nHarun: \"Kalıtsal hastalık riski yalnız akraba evliliklerinde vardır; akraba olmayanların çocuklarında çekinik hastalık görülmez.\"",
p=[("Nisa'nın görüşündeki yanılgıyı açıklayınız.","Sağlıklı görünen kişiler çekinik hastalık geninin taşıyıcısı olabilir. Nisa ve kuzeni ortak atalarından aynı geni almış olabilir; bu durumda çocuklarında hastalık görülebilir.",2,
    "Taşıyıcılığın görünüşe yansımadığını belirtip ortak ata ile ilişkilendirmeyen cevap 1 puan."),
   ("Harun'un görüşündeki yanılgıyı açıklayınız.","Akraba olmayan iki kişi de aynı çekinik genin taşıyıcısı olabilir ve çocuklarında hastalık görülebilir. Akraba evliliği bu olasılığı artırır ama riski yalnız akrabalara özgü kılmaz.",2,
    "Akraba olmayanlarda da hastalık görülebileceğini yazıp nedenini (iki taşıyıcı) açıklamayan cevap 1 puan."),
   ("Nisa ve kuzenine evlenmeden önce yapmalarını önereceğiniz iki şeyi yazınız.","Evlilik öncesi tarama testi yaptırarak taşıyıcı olup olmadıklarını öğrenmek; ailelerindeki kalıtsal hastalıkları araştırıp bir genetik danışmana başvurmak.",2,
    "Bir öneriyi doğru yazan cevap 1 puan.")])
# O10 — karar
CIZ["P43"]=kartlar([("1. çift",["Akraba değil","Kadının kardeşi","fenilketonüri hastası"]),("2. çift",["Kuzen","Ailelerinde bilinen","kalıtsal hastalık yok"]),("3. çift",["Kuzen","Ortak dedeleri","fenilketonüri taşıyıcısı"])],w=3.0,h=1.9,gen=(6,1.6),fs=9)
o(tip="karar",z="zor",g="P43",
k="Bir aile sağlığı merkezindeki genetik danışman, evlenmeye hazırlanan üç çiftin aile öykülerini kartlara yazıyor. Fenilketonüri çekinik bir genle aktarılır.",
p=[("Danışmanın tarama testine öncelik vermesi gereken çift hangisidir? Gerekçesiyle yazınız.","3. çift. Eşler kuzendir ve ortak dedelerinin taşıyıcı olduğu bilinmektedir; ikisinin de bu geni dededen almış olma olasılığı vardır.",2,
    "3. çifti seçip gerekçede yalnız \"kuzenler\" diyen ya da yalnız dedenin taşıyıcılığını yazan cevap 1 puan."),
   ("1. çiftte aile öyküsüne göre taşıyıcı olabilecek eşi ve bu çiftin çocuğunda hastalık görülmesi için gereken koşulu gerekçesiyle yazınız.","Kardeşi hasta olduğu için kadının taşıyıcı olma olasılığı vardır (anne ve babası taşıyıcıdır). Çocukta hastalık görülmesi için erkeğin de aynı genin taşıyıcısı olması gerekir.",3,
    "Kadının taşıyıcı olabileceğini gerekçesiyle yazıp erkeğin durumunu belirtmeyen cevap 2 puan; yalnız \"kadın taşıyıcıdır\" diyen cevap 1 puan."),
   ("2. çiftin \"Ailemizde hasta yok, test yaptırmamıza gerek yok.\" demesine nasıl bir cevap verirsiniz?","Taşıyıcılar hastalık göstermediği için ailede gen fark edilmeden bulunabilir; kuzen oldukları için aynı geni taşıma olasılıkları daha yüksektir, test yaptırmaları yararlıdır.",2,
    "Testin yararlı olduğunu söyleyip gerekçeyi taşıyıcıların gizli kalmasına ya da akrabalığa bağlamayan cevap 1 puan.")])
# O11 — deney tasarlatan (bilgilendirme çalışmasının etkisi)
CIZ["P44"]=sutun(["Biliyor","Bilmiyor","Kararsız"],[30,52,18],"Katılımcı oranı (%)",renk=["#81c784","#e57373","#bdbdbd"],ylim=62,gen=(4.4,3))
o(tip="deney_tasarimi",z="zor",g="P44",
k="Bir ilçe sağlık müdürlüğü, gençlere yönelik bir anket yapıyor. Ankette \"Akraba evliliğinin çocuklarda çekinik kalıtsal hastalık riskini artırdığını biliyor musunuz?\" sorusuna verilen temsilî cevaplar grafikte gösterilmiştir. Müdürlük, okullarda bilgilendirme seminerleri düzenlemeyi planlıyor.",
p=[("Grafiğe göre bilgilendirme çalışmasına neden ihtiyaç duyulduğunu açıklayınız.","Katılımcıların yalnız %30'u riski bildiğini söylemiştir; %52'si bilmemekte, %18'i kararsızdır. Gençlerin yaklaşık %70'inin bilgilendirilmesi gerekir.",2,
    "Grafikten bir değer kullanmadan yalnız \"çoğu bilmiyor\" diyen cevap 1 puan."),
   ("Seminerlerin işe yarayıp yaramadığını anlamak için nasıl bir çalışma tasarlarsınız? Ölçümleri ne zaman ve kimlerle yapacağınızı yazınız.","Seminer verilecek okullardaki gençlere seminerden önce ve sonra aynı anket uygulanır; ayrıca seminer verilmeyen benzer okullardan bir karşılaştırma grubuna da aynı zamanlarda anket yapılır. Seminer grubundaki \"biliyor\" oranındaki artış karşılaştırma grubuyla kıyaslanır.",3,
    "Önce-sonra ölçümü önerip karşılaştırma grubunu yazmayan cevap 2 puan; yalnız \"seminerden sonra anket yaparım\" diyen cevap 1 puan."),
   ("Seminerde gençlere verilmesi gereken iki temel bilgiyi yazınız.","Akraba olan eşlerin aynı çekinik hastalık genini taşıma olasılığının daha yüksek olduğu; evlilik öncesi tarama ve genetik danışmanlıkla riskin önceden öğrenilebileceği.",2,
    "Bir temel bilgiyi doğru yazan cevap 1 puan.")])
# O12 — neden-sonuç (gizli taşıyıcılar)
CIZ["P45"]=soyagaci({1:(0,4,"E","T","1"),2:(1.5,4,"K","S","2"),3:(-.6,2,"K","S","3"),4:(.75,2,"E","T","4"),5:(2.1,2,"K","S","5"),6:(3.5,2,"E","S","6"),
   7:(.75,0,"E","T","7"),8:(2.1,0,"K","S","8"),9:(3.5,0,"K","S","9")},
   [(1,2,False),(3,4,False),(5,6,False),(7,8,True)],[(0,[4,5]),(1,[7]),(2,[8,9])],gen=(5.8,3.3))
o(tip="neden_sonuc",z="orta",g="P45",
k="Bir ailenin üç kuşağı soy ağacında gösterilmiştir. Testlerle taşıyıcı olduğu belirlenen bireyler yarı dolu sembolle işaretlenmiştir. 7 ve 8 numaralı kuzenler evlenmeyi düşünmektedir. Hastalık çekinik genle aktarılır.",
p=[("Ailede hiç hasta birey bulunmamasına rağmen hastalık geninin üç kuşak boyunca aktarılabilmesinin nedenini açıklayınız.","Hastalık geni taşıyıcılarda (1, 4, 7) bulunmaktadır; taşıyıcılarda sağlıklı gen de bulunduğundan hastalık görülmez ve gen fark edilmeden kuşaktan kuşağa aktarılır.",2,
    "Taşıyıcıların hastalık göstermediğini yazıp soy ağacındaki taşıyıcıları göstermeyen cevap 1 puan."),
   ("7 ve 8 numaralı bireylerin evliliğinde çocuklarında hastalık görülebilir mi? Soy ağacındaki bilgilere göre açıklayınız.","Soy ağacına göre görülmez; 8 numaralı birey taşıyıcı değildir (AA), her çocuğa A verir. Çocukların bir kısmı taşıyıcı olabilir.",3,
    "\"Görülmez\" deyip 8'in taşıyıcı olmadığını gerekçe göstermeyen cevap 2 puan; 7'nin taşıyıcı olmasını tek başına risk sayıp \"görülür\" diyen cevap 0 puan, akrabalığı belirtip genotipleri kullanmayan cevap 1 puan."),
   ("8 numaralı bireyin test yaptırmamış olduğunu varsayarak danışmanın çifte yapacağı öneriyi gerekçesiyle yazınız.","8 numaralı bireyin de test yaptırmasını önerirdi; çünkü 8, taşıyıcı dedenin (1) torunu olan kuzenle evlenecektir ve ailede gen bulunduğu için 8'in durumu bilinmeden risk değerlendirilemez.",2,
    "Test önerip gerekçe yazmayan cevap 1 puan.")])
# O13 — karşılaştırma
CIZ["P46"]=tablo(["Özellik","1. hastalık","2. hastalık"],[["Aktarıldığı gen","Çekinik (a)","Baskın (H)"],["Hastalık için gereken gen sayısı","İki","Bir"],["Taşıyıcılar belirti gösterir mi?","Hayır","Taşıyıcı yoktur; geni\ntaşıyan hastadır"]],gen=(5.6,1.9))
o(tip="karsilastirma",z="orta",g="P46",
k="Bir genetik ders notunda iki kalıtsal hastalığın özellikleri tabloyla karşılaştırılmıştır.",
p=[("Akraba evliliği hangi hastalığın görülme olasılığını daha çok artırır? Tablodaki bilgilere dayanarak açıklayınız.","1. hastalığın. Bu hastalık çekiniktir; taşıyıcılar belirti göstermez ve hastalığın görülmesi için iki eşin de aynı geni taşıması gerekir. Akraba eşlerin aynı geni taşıma olasılığı daha yüksektir.",3,
    "1. hastalığı seçip gerekçede yalnız \"çekinik\" diyen cevap 2 puan; seçim doğru, gerekçe yok ise 1 puan."),
   ("2. hastalıkta akraba evliliğinin etkisinin neden az olduğunu açıklayınız.","Baskın hastalık için tek bir H geni yeterlidir; geni taşıyan kişi hastadır, gen gizli kalmaz. Çocuğun hasta olması için bir ebeveynden H gelmesi yeterli olduğundan eşin akraba olup olmaması olasılığı belirgin biçimde değiştirmez.",2,
    "Tek genin yeterli olduğunu yazıp akrabalıkla ilişkisini açıklamayan cevap 1 puan."),
   ("1. hastalık için hasta (aa) bir kişi ile hastalık genini taşımayan (AA) bir kişinin çocuklarının durumunu yazınız.","Çocukların hepsi Aa olur; hiçbiri hasta olmaz ama hepsi taşıyıcıdır.",2,
    "Çocukların hasta olmayacağını yazıp taşıyıcı olacaklarını belirtmeyen cevap 1 puan.")])
# O14 — grafik

CIZ["P75"]=tablo(["Dönem","Taşıyıcıların\ntoplumdaki oranı (%)","Talasemi hastası\ndoğan bebek (yılda)"],[["Taramadan önce","16","50"],["Taramanın 10. yılı","16","11"],["Taramanın 25. yılı","15","2"]],gen=(5.2,1.9))
o(tip="veri_yorumlama",z="orta",g="P75",kurgu="KG2",islev="Öğrenci üç dönemdeki taşıyıcı oranını ve hasta bebek sayısını yalnız görselden alır.",
k="Bir adada yaşayan toplumda evlenecek bütün çiftlere talasemi taşıyıcılığı testi yapılmaya, iki eşi de taşıyıcı çıkan çiftlere genetik danışmanlık verilmeye başlanıyor. Sağlık bakanlığı programın sonuçlarını temsilî verilerle tabloya işliyor. Talasemi çekinik bir genle aktarılır.",
p=[("Programın başlamasından sonraki 25 yılda tablodaki iki değerin nasıl değiştiğini karşılaştırınız.","Hasta doğan bebek sayısı yılda 50'den 2'ye düşmüştür. Taşıyıcı oranı ise %16'dan %15'e inmiş, neredeyse aynı kalmıştır.",2,
    "İki değerden yalnız birindeki değişimi sayısal değer kullanarak yazan cevap 1 puan."),
   ("Taşıyıcı oranı fazla değişmediği hâlde hasta doğan bebek sayısının azalabilmesini genetik bilgilerinizle açıklayınız.","Taşıyıcılar hasta değildir ve geni çocuklarına aktarmayı sürdürür; bu yüzden oran fazla değişmez. Hastalık ise çocuk iki ebeveynden de geni aldığında ortaya çıkar. Test sayesinde iki eşi de taşıyıcı olan çiftler riski öğrenip kararlarını buna göre verdiği için hasta bebek sayısı azalır.",3,
    "Hastalığın iki taşıyıcı ebeveynden ortaya çıktığını yazıp testin etkisini açıklamayan cevap 2 puan; yalnız \"test yapıldığı için azalmıştır\" diyen cevap 1 puan."),
   ("\"Hastalık neredeyse bitti, tarama programına son verilebilir.\" görüşünü tablodaki verileri kullanarak değerlendiriniz.","Görüş uygun değildir. Toplumda taşıyıcı oranı hâlâ %15'tir; tarama bırakılırsa iki eşi de taşıyıcı olan çiftler fark edilmez ve hasta doğan bebek sayısı yeniden artabilir.",2,
    "Görüşün uygun olmadığını yazıp taşıyıcı oranını kanıt olarak kullanmayan cevap 1 puan.")])
# O15 — model tasarlatan
GEM["P48"]=("""One panel: materials neatly arranged on a classroom table, seen from slightly above. Two identical empty paper cups side by side, a small bowl full of light blue beads and a small bowl full of dark grey beads (beads of identical size), a lined notebook with a pencil, and a small cloth to cover the cups. No people, no text, no numbers.""",[])
o(tip="deney_tasarimi",z="zor",g="P48",
k="Okul bilim şenliği için akraba evliliğinin genetik sonuçlarını anlatan bir model hazırlanacak. Masadaki malzemeler kullanılacaktır. Açık mavi boncuk sağlıklı geni (A), koyu gri boncuk çekinik hastalık genini (a) temsil edecektir.",
p=[("Masadaki malzemelerle iki taşıyıcı eşi temsil eden modeli nasıl kurarsınız? Her bardağa neler koyacağınızı yazınız.","Her bardak bir eşi temsil eder; iki bardağa da eşit sayıda (ör. 10'ar) açık mavi ve koyu gri boncuk konur.",2,
    "Bardaklara boncuk koymayı önerip eşit sayıda iki renk koyulması gerektiğini belirtmeyen cevap 1 puan."),
   ("Modelle bir \"çocuk\" oluşturmanın ve sonuçları kaydetmenin adımlarını yazınız.","1) Bardakların üstü bezle örtülür, iki bardaktan gözü kapalı birer boncuk çekilir. 2) Boncuk çifti not edilir (AA, Aa ya da aa). 3) Boncuklar kendi bardaklarına geri konur ve karıştırılır. 4) İşlem çok kez (ör. 100 kez) tekrarlanır ve sonuçlar tabloya işlenir.",3,
    "Boncukların geri konması ya da çok sayıda tekrar adımından biri eksik ama diğer adımlar doğruysa 2 puan; yalnız \"boncuk çekerim\" diyen cevap 1 puan."),
   ("100 denemede beklenen sonuçları yazınız ve bu sonuçların akraba evliliği hakkında ziyaretçilere ne anlatacağını açıklayınız.","Yaklaşık 25 AA, 50 Aa, 25 aa beklenir; çocukların yaklaşık dörtte biri hasta olur. Model, iki eşin de aynı çekinik geni taşıması durumunda hasta çocuk olasılığını gösterir; akraba eşlerde bu durumun olasılığı daha yüksek olduğu için risk artar.",2,
    "Beklenen sayıları doğru yazıp akraba evliliğiyle ilişkilendirmeyen cevap 1 puan.")])
