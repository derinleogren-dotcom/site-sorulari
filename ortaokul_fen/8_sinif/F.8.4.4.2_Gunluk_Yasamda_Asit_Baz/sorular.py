KOD="F.8.4.4.2"; AD="Asit ve bazlara günlük yaşamdan örnekler verir."
from ciz import *
# ---- asit-baz ünitesine özgü çizim yardımcıları (tüp, beher, ayraç kâğıdı, pH cetveli, renk tablosu, ağaç, kart, grafik)
import matplotlib.colors as mc, matplotlib.ticker as _mt, re as _re
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Ellipse, Circle
RN={"pembe":"#f48fb1","kırmızı":"#e53935","pembe-kırmızı":"#ec407a","mor":"#8e44ad","açık mor":"#b39ddb","mavi":"#1e88e5",
    "yeşil":"#43a047","sarı":"#fdd835","açık sarı":"#fff59d","renksiz":"#eef5fb","turuncu":"#fb8c00","kahve":"#8d4a2f",
    "kırmızı-kahve":"#a0402a","koyu kahve":"#5d3a1a","açık kahve":"#c8935a","mavi-yeşil":"#26a69a","lacivert":"#283593",
    "gri":"#9e9e9e","beyaz":"#ffffff","bulanık":"#e0e0d8","amber":"#d98b1e","koyu yeşil":"#2e7d32","sarı-yeşil":"#c0ca33"}
def _r(c): return RN.get(c,c)
def _koyu(c): return sum(mc.to_rgb(_r(c)))<1.6
def tup_ciz(ax,x,renk="renksiz",et="",ust="",dolu=.62,kab=0,cisim=None,h=2.2,w=.55,fs=9):
    """Deney tüpü: renk sıvı rengi, kab kabarcık sayısı, cisim (renk) dibe konmuş şerit."""
    y0=.3; L=h*dolu
    ax.add_patch(Rectangle((x-w/2,y0+w/2),w,L-w/2,fc=_r(renk),ec="none",zorder=2))
    ax.add_patch(Wedge((x,y0+w/2),w/2,180,360,fc=_r(renk),ec="none",zorder=2))
    ax.plot([x-w/2,x-w/2],[y0+w/2,y0+h],c="#444",lw=1.4,zorder=4); ax.plot([x+w/2,x+w/2],[y0+w/2,y0+h],c="#444",lw=1.4,zorder=4)
    ax.add_patch(matplotlib.patches.Arc((x,y0+w/2),w,w,theta1=180,theta2=360,color="#444",lw=1.4,zorder=4))
    ax.plot([x-w/2-.06,x+w/2+.06],[y0+h,y0+h],c="#444",lw=1.4,zorder=4)
    if cisim: ax.add_patch(Rectangle((x-.07,y0+.12),.14,L*.55,fc=_r(cisim),ec="#333",lw=.8,zorder=3))
    rr=np.random.RandomState(int(x*10)+kab)
    for i in range(kab):
        ax.add_patch(Circle((x+rr.uniform(-w/2+.1,w/2-.1),y0+rr.uniform(.35,L-.05)),.045,fc="white",ec="#555",lw=.6,zorder=3))
    if et: ax.text(x,y0-.12,et,ha="center",va="top",fontsize=fs,weight="bold")
    if ust: ax.text(x,y0+h+.12,ust,ha="center",va="bottom",fontsize=fs-.5)
def tupler(liste,baslik="",gen=None,ara=1.25,fs=9):
    """liste: dict(renk, et, ust, dolu, kab, cisim)"""
    n=len(liste)
    def f(ax):
        for i,t in enumerate(liste): tup_ciz(ax,i*ara,fs=fs,**t)
        alt=max(t.get("et","").count("\n") for t in liste); ust=max(t.get("ust","").count("\n") for t in liste) if any(t.get("ust") for t in liste) else -1
        ax.set_xlim(-.75,(n-1)*ara+.75); ax.set_ylim(-.45-.3*alt,2.75+(.35+.28*ust if ust>=0 else 0)); ax.set_aspect("equal"); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen or (min(1.15*n+.6,6),3.0))
def beher_ciz(ax,x,sivi="renksiz",et="",ust="",cisim=None,kab=0,boyut=1.0,dolu=.6,fs=9,cisim_renk="#b0bec5"):
    """Beher: cisim 'şerit' | 'parça' | 'yumurta' | 'tel' | 'kumaş' | None"""
    w=1.3*boyut; h=1.5*boyut; y0=.3
    ax.add_patch(Rectangle((x-w/2,y0),w,h*dolu,fc=_r(sivi),ec="none",alpha=.85,zorder=2))
    ax.plot([x-w/2,x-w/2,x+w/2,x+w/2],[y0+h,y0,y0,y0+h],c="#444",lw=1.5,zorder=4)
    ax.plot([x-w/2,x-w/2-.08],[y0+h,y0+h+.06],c="#444",lw=1.5,zorder=4)
    for k in range(1,4): ax.plot([x+w/2-.18,x+w/2],[y0+h*k/4.4,y0+h*k/4.4],c="#777",lw=.8,zorder=4)
    rr=np.random.RandomState(int(abs(x)*7)+kab)
    if cisim=="şerit": ax.add_patch(Rectangle((x-.08,y0+.03),.16,h*dolu*.75,fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.25,x+.25); by=(y0+.15,y0+h*dolu-.05)
    elif cisim=="tel": ax.plot([x-.25,x-.1,x+.05,x+.2],[y0+.05,y0+h*dolu*.6,y0+.08,y0+h*dolu*.55],c=cisim_renk,lw=2.4,zorder=3); bx=(x-.3,x+.3); by=(y0+.15,y0+h*dolu-.05)
    elif cisim=="parça": ax.add_patch(Polygon([(x-.3,y0+.02),(x-.22,y0+.28),(x+.05,y0+.34),(x+.3,y0+.2),(x+.26,y0+.02)],fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.3,x+.3); by=(y0+.35,y0+h*dolu-.05)
    elif cisim=="yumurta": ax.add_patch(Ellipse((x,y0+.3),.42,.55,fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.3,x+.3); by=(y0+.2,y0+h*dolu-.05)
    elif cisim=="kumaş": ax.add_patch(Rectangle((x-.35,y0+.03),.7,.12,fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.35,x+.35); by=(y0+.2,y0+h*dolu-.05)
    else: bx=(x-w/2+.1,x+w/2-.1); by=(y0+.1,y0+h*dolu-.05)
    for i in range(kab): ax.add_patch(Circle((rr.uniform(*bx),rr.uniform(*by)),.045,fc="white",ec="#555",lw=.6,zorder=5))
    if et: ax.text(x,y0-.1,et,ha="center",va="top",fontsize=fs,weight="bold")
    if ust: ax.text(x,y0+h+.12,ust,ha="center",va="bottom",fontsize=fs-.5)
def beherler(liste,baslik="",gen=None,ara=1.75,fs=9):
    n=len(liste)
    def f(ax):
        for i,b in enumerate(liste): beher_ciz(ax,i*ara,fs=fs,**b)
        alt=max(b.get("et","").count("\n") for b in liste); ust=max(b.get("ust","").count("\n") for b in liste) if any(b.get("ust") for b in liste) else -1
        ax.set_xlim(-.9,(n-1)*ara+.9); ax.set_ylim(-.45-.28*alt,2.0+(.35+.27*ust if ust>=0 else 0)); ax.set_aspect("equal"); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen or (min(1.6*n+.5,6),2.8))
def kagitlar(liste,baslik="",gen=None,fs=9):
    """Ayraç kâğıdı şeritleri: dict(once, sonra, et, ust). Alt yarı sıvıya batırılan kısımdır."""
    n=len(liste)
    def f(ax):
        for i,k in enumerate(liste):
            x=i*1.2
            ax.add_patch(Rectangle((x-.25,1.0),.5,1.2,fc=_r(k["once"]),ec="#444",lw=1,zorder=2))
            ax.add_patch(Rectangle((x-.25,.2),.5,.8,fc=_r(k.get("sonra",k["once"])),ec="#444",lw=1,zorder=2))
            ax.plot([x-.33,x+.33],[1.0,1.0],"--",c="#555",lw=.8,zorder=3)
            if k.get("et"): ax.text(x,.08,k["et"],ha="center",va="top",fontsize=fs,weight="bold")
            if k.get("ust"): ax.text(x,2.3,k["ust"],ha="center",va="bottom",fontsize=fs-.5)
        alt=max(k.get("et","").count("\n") for k in liste)
        ax.text((n-1)*1.2+.45,1.0,"ıslatılan\nkısım ↓",fontsize=7.5,va="center",ha="left",color="#555")
        ax.set_xlim(-.6,(n-1)*1.2+1.35); ax.set_ylim(-.35-.28*alt,2.75); ax.set_aspect("equal"); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen or (min(1.05*n+1.2,6),2.9))
PHR=["#d50000","#ff1744","#ff6d00","#ff9100","#ffc400","#ffea00","#c6ff00","#76d275","#26a69a","#00acc1","#1e88e5","#3949ab","#5e35b1","#6a1b9a","#4a148c"]
def ph_cetvel(isaret=(),renkli=True,sayi=True,bolge=True,baslik="",gen=(6,2.2),ok_alt=()):
    """isaret: [(pH, yazı)] cetvelin üstünde; ok_alt: [(pH, yazı)] altında."""
    def f(ax):
        for i in range(15): ax.add_patch(Rectangle((i-.5,0),1,.6,fc=PHR[i] if renkli else "#f5f5f5",ec="#333",lw=.8))
        if sayi:
            for i in range(15): ax.text(i,.3,str(i),ha="center",va="center",fontsize=9,weight="bold",color="white" if renkli and i not in (5,6,7) else "#222")
        if bolge:
            ax.annotate("",(-.5,-.25),(6.5,-.25),arrowprops=dict(arrowstyle="<-",lw=1.2)); ax.text(3,-.32,"asitlik artar",ha="center",va="top",fontsize=8.5)
            ax.annotate("",(14.5,-.25),(7.5,-.25),arrowprops=dict(arrowstyle="<-",lw=1.2)); ax.text(11,-.32,"bazlık artar",ha="center",va="top",fontsize=8.5)
            ax.text(7,-.32,"nötr",ha="center",va="top",fontsize=8.5)
        sv=sorted(isaret)
        for j,(p,y) in enumerate(sv):
            hy=.95+.42*(j%2)
            ax.annotate(y,(p,.62),(p,hy),ha="center",va="bottom",fontsize=8.5,arrowprops=dict(arrowstyle="-|>",lw=1,color="#333"))
        for j,(p,y) in enumerate(sorted(ok_alt)):
            hy=-.95-.4*(j%2)
            ax.annotate(y,(p,-.02),(p,hy),ha="center",va="top",fontsize=8.5,arrowprops=dict(arrowstyle="-|>",lw=1,color="#333"))
        ax.set_xlim(-.8,14.8); ax.set_ylim(-1.75 if ok_alt else -.75,1.9 if sv else .8); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen)
def renk_tablo(bas,satir,gen=None,fs=9,ilk_gen=1.9,gen_h=1.45):
    """bas: başlıklar; satir: hücreler. Hücre 'renk:<ad>' ise o renkte boyanır ve adı yazılır."""
    nr=len(satir)+1; nc=len(bas)
    def f(ax):
        ws=[ilk_gen]+[gen_h]*(nc-1); xs=np.cumsum([0]+ws)
        for i in range(nr):
            for j in range(nc):
                y=(nr-1-i)*.6; v=bas[j] if i==0 else satir[i-1][j]; fc="#dbe8f5" if i==0 else "white"; tc="#222"
                if isinstance(v,str) and v.startswith("renk:"):
                    v=v[5:]; fc=_r(v); tc="white" if _koyu(v) else "#222"
                ax.add_patch(Rectangle((xs[j],y),ws[j],.6,fc=fc,ec="#333",lw=1))
                ax.text(xs[j]+ws[j]/2,y+.3,v,ha="center",va="center",fontsize=fs,weight="bold" if i==0 or j==0 else "normal",color=tc)
        ax.set_xlim(-.05,xs[-1]+.05); ax.set_ylim(-.05,nr*.6+.05); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,(ilk_gen+gen_h*(nc-1))*.9+.3),.55*nr+.3))
def agac(ifade,gen=(6,4.4)):
    """Tanılayıcı dallanmış ağaç: ifadeler (I, II, III) üstte yazılı; I -> II -> III, 8 çıkış. Üst dal D, alt dal Y."""
    def f(ax):
        def kutu(x,y,t): ax.text(x,y,t,ha="center",va="center",fontsize=10,weight="bold",bbox=dict(boxstyle="round,pad=.3",fc="#e3f2fd",ec="#1565c0"))
        def kol(a,b,t,ust):
            ax.plot([a[0]+.3,b[0]-.3],[a[1],b[1]],c="#555",lw=1.2)
            ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+(.13 if ust else -.13),t,ha="center",va="bottom" if ust else "top",fontsize=9,weight="bold",color="#2e7d32" if t=="D" else "#c62828")
        for i,t in enumerate(ifade):
            ax.text(-.4,4.35-.5*i,f"{'I'*(i+1) if i<3 else i+1}. {t}",ha="left",va="center",fontsize=9)
        ax.add_patch(FancyBboxPatch((-.5,4.35-.5*(len(ifade)-1)-.28),7.6,.5*(len(ifade)-1)+.56,boxstyle="round,pad=.02",fc="#fafafa",ec="#999",lw=.8,zorder=0))
        kutu(0,0,"I"); k2=[(2,1.6),(2,-1.6)]
        for k,u in zip(k2,(1,0)): kol((0,0),k,"D" if u else "Y",u); kutu(*k,"II")
        n=1
        for k in k2:
            for dy,u in ((.8,1),(-.8,0)):
                k3=(4,k[1]+dy); kol(k,k3,"D" if u else "Y",u); kutu(*k3,"III")
                for dy2,u2 in ((.38,1),(-.38,0)):
                    e=(6,k3[1]+dy2); kol(k3,e,"D" if u2 else "Y",u2)
                    ax.text(e[0]+.05,e[1],f"{n}. çıkış",ha="left",va="center",fontsize=8.5); n+=1
        ax.set_xlim(-.6,7.2); ax.set_ylim(-2.8,4.75); ax.axis("off")
    return (f,gen)
def kartlar(liste,sutun=3,gen=None,fs=8.5,renk="#fffde7",kenar="#f9a825",h=1.0):
    """Bilgi kartları: (başlık, metin). Metin satırları \\n ile."""
    n=len(liste); sat=(n+sutun-1)//sutun
    def f(ax):
        for i,(b,m) in enumerate(liste):
            x=(i%sutun)*2.1; y=-(i//sutun)*(h+.3)
            ax.add_patch(FancyBboxPatch((x,y),1.9,h,boxstyle="round,pad=.04",fc=renk,ec=kenar,lw=1.3))
            ax.text(x+.95,y+h-.12,b,ha="center",va="top",fontsize=fs+.5,weight="bold")
            ax.text(x+.95,y+h-.38,m,ha="center",va="top",fontsize=fs-.5,linespacing=1.25)
        ax.set_xlim(-.1,sutun*2.1-.1); ax.set_ylim(-(sat-1)*(h+.3)-.1,h+.1); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,2.0*sutun),(h+.3)*sat*.95+.2))
def _vir(fn,x=False):
    def g(ax):
        fn(ax); ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        if x: ax.xaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return g
def cizgiler(x,ys,etik,xl,yl,stil=("-o","-s","-^","-d"),ylim=None,xlim=None,gen=(5.2,3),yatay=None,yatay_et="",xt=None):
    def f(ax):
        for y,e,s_ in zip(ys,etik,stil): ax.plot(x if not isinstance(x[0],(list,tuple)) else x[ys.index(y)],y,s_,label=e)
        if xt is not None: ax.set_xticks(xt)
        else: ax.set_xticks(x)
        ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if xlim: ax.set_xlim(*xlim)
        if yatay is not None: ax.axhline(yatay,c="#777",ls="--",lw=1,label=yatay_et or None)
        if len(ys)>1 or etik[0] or yatay_et: ax.legend(fontsize=8,loc="lower center",bbox_to_anchor=(.5,1.0),ncol=3,frameon=False)
        ax.spines[["top","right"]].set_visible(False)
    return (_vir(f,True),gen)
def cubuklar(ad,de,yl,renk="#64b5f6",ylim=None,gen=(5.2,3),yatay=None,yatay_et="",xl="",etiket=True):
    def f(ax):
        ax.bar(ad,de,color=[_r(c) for c in renk] if isinstance(renk,(list,tuple)) else renk,ec="#333")
        ax.set_ylabel(yl); ax.spines[["top","right"]].set_visible(False)
        if xl: ax.set_xlabel(xl)
        if ylim: ax.set_ylim(*ylim)
        if yatay is not None:
            ax.axhline(yatay,c="#555",ls="--",lw=1,label=yatay_et or None)
            if yatay_et: ax.legend(fontsize=8,loc="lower center",bbox_to_anchor=(.5,1.0),frameon=False)
        if etiket:
            for i,v in enumerate(de): ax.text(i,v+(ax.get_ylim()[1])*.015,f"{v:g}".replace(".",","),ha="center",va="bottom",fontsize=9)
        ax.tick_params(axis="x",labelsize=8.5)
    return (_vir(f),gen)
def ciftcubuk(ad,s1,s2,e1,e2,yl,renk=("#64b5f6","#ffb74d"),ylim=None,gen=(5.4,3),yt=None):
    def f(ax):
        x=np.arange(len(ad)); ax.bar(x-.2,s1,.4,color=renk[0],ec="#333",label=e1); ax.bar(x+.2,s2,.4,color=renk[1],ec="#333",label=e2)
        ax.set_xticks(x); ax.set_xticklabels(ad,fontsize=8.5); ax.set_ylabel(yl); ax.legend(fontsize=8); ax.spines[["top","right"]].set_visible(False)
        if ylim: ax.set_ylim(*ylim)
        if yt is not None: ax.set_yticks(yt)
    return (_vir(f),gen)
def sema(adimlar,dikey=False,renk="#e8f5e9",kenar="#2e7d32",gen=None,fs=8.5,w=1.7,h=.85):
    """Akış şeması: kutu metinleri (\\n ile satır), oklarla."""
    n=len(adimlar)
    def f(ax):
        for i,a in enumerate(adimlar):
            x,y=(0,-i*(h+.5)) if dikey else (i*(w+.45),0)
            ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.03",fc=renk,ec=kenar,lw=1.3))
            ax.text(x+w/2,y+h/2,a,ha="center",va="center",fontsize=fs,linespacing=1.2)
            if i<n-1:
                if dikey: ax.annotate("",(w/2,y-.47),(w/2,y-.03),arrowprops=dict(arrowstyle="-|>",lw=1.4))
                else: ax.annotate("",(x+w+.43,h/2),(x+w+.03,h/2),arrowprops=dict(arrowstyle="-|>",lw=1.4))
        if dikey: ax.set_xlim(-.1,w+.1); ax.set_ylim(-(n-1)*(h+.5)-.1,h+.1)
        else: ax.set_xlim(-.1,n*(w+.45)-.35); ax.set_ylim(-.1,h+.1)
        ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or ((2.2,(h+.5)*n*.85) if dikey else (min(6,(w+.45)*n*.95),1.25)))
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
def venn(sol,orta,sag,b1,b2,gen=(5.2,3.2)):
    def f(ax):
        ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.2,2.6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Circle((-.95,0),1.95,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(Circle((.95,0),1.95,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.85,sol),(0,orta),(1.85,sag)):
            for i,t in enumerate(L): ax.text(xs,.6*(len(L)-1)/2-.6*i,t,ha="center",va="center",fontsize=9)
    return (f,gen)
def _harf_duzelt():
    """Çözümlerdeki 'X seçeneği' göndermelerini, kurucunun şıkları karıştırmasından sonraki harflere çevirir
    (kur2.py'deki harfler() ile aynı algoritma; s listesinde yazılış sırası A, B, C, D kabul edilir)."""
    import random as _rd
    n=len(T); sabit={i:"ABCD"[x["s"].index(x["dogru"])] for i,x in enumerate(T) if x.get("sira")}
    r=_rd.Random(KOD)
    while True:
        h=list("ABCD"*(n//4+1))[:n]
        for v in sabit.values(): h.remove(v)
        r.shuffle(h)
        for i in sorted(sabit): h.insert(i,sabit[i])
        if all(not (h[i]==h[i-1]==h[i-2]) for i in range(2,n)): break
    for x,hh in zip(T,h):
        if x.get("sira"): continue
        yer=["ABCD".index(hh)]+[j for j in range(4) if j!="ABCD".index(hh)]
        m={"ABCD"[i]:"ABCD"[yer[i]] for i in range(4)}
        def ce(t): return _re.sub(r"\b[ABCD](?=(?: ve [ABCD])? seçene)",lambda mm:m[mm.group(0)],t)
        x["coz"]=ce(x["coz"]); x["cel"]=[c if c is None else ce(c) for c in x["cel"]]
def phmetreler(liste,gen=None,ara=1.9,fs=9):
    """pH metreli beherler: dict(ph (gösterge yazısı), sivi (renk), et (alt yazı))"""
    n=len(liste)
    def f(ax):
        for i,b in enumerate(liste):
            x=i*ara; beher_ciz(ax,x,sivi=b.get("sivi","renksiz"),et=b.get("et",""),fs=fs)
            ax.plot([x+.15,x+.15],[.45,2.05],c="#333",lw=2.2,zorder=6); ax.add_patch(Rectangle((x+.09,.38),.12,.14,fc="#90a4ae",ec="#333",lw=.8,zorder=6))
            ax.plot([x+.15,x+.15,x-.2],[2.05,2.25,2.25],c="#555",lw=1,zorder=6)
            ax.add_patch(FancyBboxPatch((x-.68,2.25),.9,.48,boxstyle="round,pad=.03",fc="#37474f",ec="#222",lw=1,zorder=6))
            ax.add_patch(Rectangle((x-.6,2.33),.74,.32,fc="#c5e1a5",ec="#222",lw=.6,zorder=7))
            ax.text(x-.23,2.49,str(b["ph"]),ha="center",va="center",fontsize=fs+1,weight="bold",family="DejaVu Sans Mono",zorder=8)
            ax.text(x-.23,2.79,"pH",ha="center",va="bottom",fontsize=fs-1.5,zorder=8)
        alt=max(b.get("et","").count("\n") for b in liste)
        ax.set_xlim(-.95,(n-1)*ara+.9); ax.set_ylim(-.45-.28*alt,3.05); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.55*n+.4,6),3.0))

# ===================== TEST =====================
# 1
GEM["P01"]=("""One wide panel: a clean kitchen counter seen straight from the front, six items standing in a single row with equal spacing, each item clearly separated so it can be numbered below. Left to right: (1) a whole yellow lemon and a lemon cut in half showing juicy segments; (2) a white ceramic bowl full of thick white yogurt with a spoon in it; (3) a rectangular bar of soap with white foam bubbles around it on a soap dish; (4) a red apple with a bite taken out; (5) a toothbrush lying across the top of an open toothpaste tube, with a white-and-mint stripe of paste on the bristles; (6) a small open box of white baking soda powder with a measuring spoon of the powder beside it. All items roughly the same height on screen. No text on any packaging, no numbers, no letters.""",["1","2","3","4","5","6"])
q("siniflandirma","görselli","kolay",
"Ev ekonomisi dersinde öğretmen, mutfak tezgâhına günlük hayatta sık kullanılan altı maddeyi diziyor ve öğrencilerden bunları asidik ve bazik olarak gruplamalarını istiyor.\n\n**Tezgâhtaki maddelerden hangilerinin hepsi bazik özellik gösterir?**",
["3, 5 ve 6","1, 2 ve 4","2, 3 ve 5","1, 4 ve 6"],
[None,"Limon (sitrik asit), yoğurt (laktik asit) ve elma (malik asit) asidik maddelerdir; bu grup tam tersidir.",
 "Yoğurt laktik asit içerdiği için asidiktir; sabun ve diş macunu doğru seçilse de grup karışıktır.",
 "Limon ile elma asidiktir; yalnız kabartma tozu bu grupta baziktir."],
"Tezgâhta sabun (3), diş macunu (5) ve kabartma tozu (6) bazik maddelerdir; sabun ve diş macunu kaygan yapılıdır, kabartma tozu da bazik bir tuz içerir. Limon, yoğurt ve elma ise sırasıyla sitrik asit, laktik asit ve malik asit içerdiği için asidiktir. C seçeneğini işaretleyen öğrenci yoğurdun ekşi tadını gözden kaçırıp onu süt gibi bir besin olarak düşünmüştür.","P01")
# 2
CIZ["P02"]=kartlar([("K: Lavabo açıcı","İçindekiler:\nsodyum hidroksit"),("L: Cam temizleyici","İçindekiler:\namonyak, su"),
                    ("M: Kireç çözücü","İçindekiler:\nhidroklorik asit"),("N: Mide ilacı","İçindekiler:\nmagnezyum hidroksit")],sutun=2,gen=(4.6,2.6))
q("karsilastirma","görselli","kolay",
"Bir marketin temizlik reyonunda çalışan görevli, ürünlerin arka yüzündeki içerik bilgilerini kartlara yazarak reyon panosuna asıyor.\n\n**Kartlardaki ürünlerden hangisi, içeriğine göre diğer üçünden farklı gruptadır?**",
["M","K","L","N"],
[None,"Sodyum hidroksit kuvvetli bir bazdır; K, L ve N ile aynı gruptadır.",
 "Amonyak bazik özellik gösterir; cam temizleyici bazik ürünler grubundadır.",
 "Mide ilacı mide özsuyunun asitliğini azaltmak için kullanılan bazik bir ilaçtır; farklı olan o değildir."],
"Karttaki içeriklere bakıldığında K'de sodyum hidroksit, L'de amonyak, N'de magnezyum hidroksit bulunur; bunların hepsi bazdır. M'deki kireç çözücü ise hidroklorik asit içerir ve asidik tek üründür. N seçeneği güçlü bir çeldiricidir: mide ilacı bir \"ilaç\" olduğu için temizlik ürünlerinden ayrı sanılabilir, ama içerik bakımından o da baziktir.","P02")
# 3
CIZ["P03"]=tablo(["Madde","Tadı / dokunuşu","İçerdiği madde"],[["Limon suyu","ekşi","sitrik asit"],["Ayran","ekşimsi","laktik asit"],["Kabartma tozu","acımsı","sodyum bikarbonat"],["Sabun","kaygan","sodyum hidroksit kaynaklı"],["Elma","ekşimsi","malik asit"]],gen=(5.6,2.4))
q("veri_yorumlama","tablolu","kolay",
"Bir beslenme uzmanı, okulda verdiği seminerde mutfakta ve banyoda bulunan bazı maddelerin özelliklerini tabloda özetliyor. (Uyarı: Laboratuvarda hiçbir madde tadılmaz; bu bilgiler günlük deneyimlerden derlenmiştir.)\n\n**Tablodaki bilgilerle ulaşılabilecek en uygun genelleme hangisidir?**",
["Ekşi tadı olan besinlerin içinde asit bulunur.","Acımsı tadı olan maddeler asittir.","Asitler yalnızca meyvelerde bulunur.","Kaygan maddelerin hepsi besin olarak kullanılır."],
[None,"Acımsı tat tabloda kabartma tozunda görülür ve o madde baziktir; bu yargı ters kurulmuştur.",
 "Tabloda ayran da laktik asit içerir; asit yalnızca meyvelerde değildir.",
 "Tablodaki tek kaygan madde sabundur ve besin değildir."],
"Tabloda ekşi ya da ekşimsi tadı olan limon suyu, ayran ve elmanın her biri bir asit (sitrik, laktik, malik asit) içerir. Acımsı ve kaygan maddeler ise kabartma tozu ve sabundur; bunlar bazik özellik gösterir. C seçeneği, ayranın da asit içerdiği gözden kaçırıldığında seçilir; tablodaki veriler asitlerin süt ürünlerinde de bulunduğunu gösterir.","P03")
# 4
q("gorus_degerlendirme","bağlam","orta",
"Fen kulübünde \"Asitler ve bazlar evimizin neresinde?\" konusu tartışılıyor.\nAslı: \"Bazlar yalnızca temizlik ürünlerinde bulunur, yiyip içtiğimiz hiçbir şeyde baz yoktur.\"\nBaran: \"Midemizde de bir asit bulunur; yani asitler vücudumuzda da vardır.\"\nCemre: \"Mide ekşimesinde içilen bazı ilaçlar baziktir.\"\n\n**Hangi öğrencilerin söyledikleri doğrudur?**",
["Baran ve Cemre","Yalnız Aslı","Aslı ve Baran","Yalnız Cemre"],
[None,"Kabartma tozu, yumurta akı ve mide ilaçları gibi yenilen ya da içilen bazik maddeler vardır; Aslı yanılmaktadır.",
 "Baran doğru söylese de Aslı'nın görüşü yanlıştır; mutfakta da bazik maddeler bulunur.",
 "Cemre doğrudur ama Baran da doğrudur; mide özsuyu hidroklorik asit içerir."],
"Mide özsuyunda hidroklorik asit bulunur; bu nedenle Baran'ın asitlerin vücudumuzda da olduğu yargısı doğrudur. Mide ekşimesinde kullanılan ilaçlar magnezyum hidroksit gibi bazlar içerir; Cemre de haklıdır. Aslı'nın görüşü yaygın bir yanılgıdır: kabartma tozu ve mide ilacı gibi ağızdan alınan bazik maddeler de vardır.")
# 5
GEM["P05"]=("""Two panels side by side. Panel 1 (left): a close-up of a forest path where a child's bare forearm (only the forearm and hand, wearing a short-sleeved shirt) has a few small red bumps, and several red wood ants are crawling on a log next to the arm. Panel 2 (right): a close-up of a stinging nettle plant with its serrated leaves and tiny stinging hairs drawn clearly (shown magnified in a circular inset), and a child's hand pulling back from the leaf, with small red bumps on the back of the hand. No text, no numbers, no arrows.""",["1","2"])
q("neden_sonuc","görselli","orta",
"Doğa yürüyüşünde rehber, öğrencilere yaşadıkları iki küçük kazayı hatırlatıp iki durumdaki yanmanın aynı tür bir maddeden kaynaklandığını söylüyor.\n\n**Rehberin bahsettiği, karıncada ve ısırgan otunda bulunan madde aşağıdakilerden hangisidir?**",
["Formik asit","Sitrik asit","Sodyum hidroksit","Laktik asit"],
[None,"Sitrik asit limon ve portakal gibi turunçgillerde bulunur; karınca ve ısırgan otuyla ilgisi yoktur.",
 "Sodyum hidroksit bir bazdır ve lavabo açıcılarda bulunur; canlıların savunma salgısı değildir.",
 "Laktik asit yoğurtta ve yorulan kaslarda oluşur; karınca salgısının asidi değildir."],
"Çizimin ilk bölümünde karıncaların değdiği kolda, ikinci bölümünde ısırgan otu tüylerine değen elde kızarıklık görülür. Karınca salgısında ve ısırgan otunun yakıcı tüylerinde formik asit (karınca asidi) bulunur; adı da karıncadan gelir. Laktik asit de canlılarda oluşan bir asit olduğu için en güçlü çeldiricidir, ama yoğurtta ve kaslarda bulunur.","P05")
# 6
CIZ["P06"]=venn(["Ekmek","Zeytinyağı"],["Sirke","Limon"],["Tuz ruhu","Akü sıvısı"],"Mutfakta kullanılanlar","Asidik olanlar")
q("model_benzetme","görselli","kolay",
"Ceren, evde kullanılan bazı maddeleri iki kümeli bir şemaya yerleştiriyor. Sonra kesişim bölgesinin ne anlama geldiğini arkadaşlarına açıklıyor.\n\n**Ceren'in şemasına göre aşağıdakilerden hangisi doğru bir çıkarımdır?**",
["Sirke hem mutfakta kullanılır hem de asidiktir.","Tuz ruhu mutfakta kullanılan asidik bir besindir.","Ekmek ve zeytinyağı asidik maddelerdir.","Akü sıvısı mutfakta kullanılan bazik bir maddedir."],
[None,"Tuz ruhu kümelerin kesişiminde değil, yalnız \"Asidik olanlar\" kümesindedir; yenip içilmez.",
 "Ekmek ve zeytinyağı yalnız mutfak kümesindedir; asidik olarak gösterilmemiştir.",
 "Akü sıvısı asidik kümesindedir (sülfürik asit) ve mutfakta kullanılmaz."],
"Şemada iki kümenin kesişiminde sirke ve limon yer alır; bu, bu maddelerin hem mutfakta kullanıldığını hem de asidik olduğunu gösterir. Tuz ruhu (hidroklorik asit) ve akü sıvısı (sülfürik asit) yalnız asidik kümesindedir; bunlar mutfakta kullanılmaz. B seçeneği, \"asit\" sözcüğü geçen her maddenin yenebileceğini sanan bir yanılgıya dayanır.","P06")
# 7
CIZ["P07"]=cubuklar(["Mutfak","Banyo","Garaj","Çamaşır\nodası"],[6,2,1,1],"Asidik ürün sayısı",renk="#ef9a9a",ylim=(0,8),gen=(4.6,2.8))
q("veri_yorumlama","grafikli","orta",
"Doruk, evindeki ürünlerin etiketlerini inceleyerek asit içerenleri odalara göre sayıyor ve sonuçları grafikle gösteriyor.\n\n**Doruk'un grafiği aşağıdaki yorumlardan hangisini destekler?**",
["Asidik ürünlerin çoğu mutfakta bulunmaktadır.","Banyoda hiç bazik ürün bulunmamaktadır.","Garajda yalnızca bazik ürünler bulunmaktadır.","Evde bazik ürünlerden çok asidik ürün vardır."],
[None,"Grafik yalnız asidik ürünleri gösterir; banyodaki bazik ürünler hakkında bilgi vermez.",
 "Garajda 1 asidik ürün sayılmıştır (örneğin akü); \"yalnızca bazik\" yargısı grafikle çelişir.",
 "Bazik ürün sayıları grafikte yoktur; iki grup karşılaştırılamaz."],
"Grafikte toplam 10 asidik ürünün 6'sı mutfakta sayılmıştır; asidik ürünlerin çoğunun mutfakta olduğu söylenebilir. Sirke, limon, yoğurt, turşu gibi ekşi besinler bunun nedenidir. D seçeneği güçlü bir çeldiricidir; ancak grafik bazik ürünleri saymadığı için iki grup arasında karşılaştırma yapılamaz.","P07")
# 8
q("karar_tasarim","uzun şıklı","kolay",
"Damla'nın annesi, çaydanlığın dibinde oluşan beyaz kireç tabakasını kimyasal bir temizleyici almadan, mutfaktaki malzemelerle temizlemek istiyor. Kirecin asidik maddelerle çözülebildiğini biliyor.\n\n**Annenin seçmesi gereken malzeme ve gerekçesi hangi seçenekte doğru verilmiştir?**",
["Sirke; asidik olduğu için kireçle tepkimeye girip onu çözer.",
 "Kabartma tozu; bazik olduğu için kireçle tepkimeye girip onu çözer.",
 "Sıvı sabun; kaygan olduğu için kireci yüzeyden kaydırır.",
 "Tuzlu su; nötr olduğu için çaydanlığa zarar vermeden kireci çözer."],
[None,"Kabartma tozu bazdır; kireç asidik değil bazik karakterli olduğundan bazla çözülmez.",
 "Sabunun kayganlığı bazik özelliğinden gelir ama kireç tabakasını çözmez.",
 "Tuzlu su nötrdür; kireci çözecek asitlik özelliği yoktur."],
"Kökte kirecin asidik maddelerle çözüldüğü bilgisi verilmiştir; mutfakta bulunan sirke asetik asit içeren asidik bir maddedir. Sirke kireçle tepkimeye girerek onu çözer, bu nedenle evlerde çaydanlık ve musluk kireci için kullanılır. B seçeneğindeki kabartma tozu da mutfakta bulunur ama baziktir; kireci çözmek için uygun değildir.")
# 9
CIZ["P09"]=tablo(["Ürün","Öğrencinin yazdığı grup"],[["Portakal suyu","asidik"],["Diş macunu","asidik"],["Çamaşır suyu","bazik"],["Gazlı içecek","asidik"],["Sabun","bazik"]],gen=(4.4,2.4))
q("hata_bulma","tablolu","kolay",
"Ödevini kontrol ettiren Elif, beş ürünü asidik ve bazik olarak gruplandırdığı tabloyu öğretmenine gösteriyor. Öğretmen, tabloda yalnızca bir hata olduğunu söylüyor.\n\n**Elif'in tablosundaki hatalı satır hangisidir?**",
["Diş macunu","Portakal suyu","Çamaşır suyu","Gazlı içecek"],
[None,"Portakal suyu sitrik asit içerir ve asidiktir; satır doğrudur.",
 "Çamaşır suyu bazik bir temizlik maddesidir; satır doğrudur.",
 "Gazlı içecekler karbonik asit içerir ve asidiktir; satır doğrudur."],
"Tabloda portakal suyu, gazlı içecek asidik; çamaşır suyu ve sabun bazik olarak doğru yazılmıştır. Diş macunu ise hafif bazik bir maddedir; ağızdaki bakterilerin oluşturduğu asitlerin etkisini azaltmaya yardımcı olur. Elif'in hatası diş macununu asidik grubuna yazmasıdır; çamaşır suyunu asit sanan öğrenci çamaşır suyu satırını seçer, oysa çamaşır suyu baziktir.","P09")
# 10
q("varsayim","bağlam","zor",
"Mide özsuyu, hidroklorik asit içerdiği için çok asidiktir. Bu asit, besinlerle mideye gelen mikropların çoğunu öldürür ve proteinlerin sindirimine yardımcı olur.\n\n**Bir kişinin midesi hiç asit üretemeseydi aşağıdakilerden hangisinin olması beklenirdi?**",
["Mikroplar yüzünden hastalanma olasılığı artardı.","Mide ekşimesi daha sık görülürdü.","Mide ilaçlarına daha çok ihtiyaç duyulurdu.","Proteinler midede daha hızlı sindirilirdi."],
[None,"Mide ekşimesi midedeki asidin fazlalığından ya da yemek borusuna kaçmasından kaynaklanır; asit yokken beklenmez.",
 "Mide ilaçları bazdır ve fazla asidi azaltmak için kullanılır; asit hiç yoksa bu ilaçlara gerek kalmaz.",
 "Asit protein sindirimine yardımcı olduğu için yokluğunda sindirim hızlanmaz, yavaşlar."],
"Kökte mide asidinin iki görevi verilmiştir: mikropları öldürmek ve protein sindirimine yardım etmek. Asit hiç üretilmezse mikroplar canlı kalır ve hastalanma olasılığı artar; protein sindirimi de yavaşlar. B ve C seçenekleri asit fazlalığında görülen durumlardır; asidin yokluğunda bu sorunlar beklenmez.")
# 11
GEM["P11"]=("""Single panel, side cut-away view of a car engine compartment with the hood open. In the foreground, a car battery (a black rectangular box with two terminal posts on top, one red cap and one black cap) is drawn partly transparent, showing the liquid inside its cells. A mechanic's hands wearing thick rubber gloves are disconnecting a cable from one terminal; the mechanic's face is partly visible at the top edge, wearing clear protective safety goggles. Next to the battery on the edge of the engine bay there is a small hazard pictogram of a corrosion symbol (two drops falling on a hand and a surface) drawn as a simple diamond-shaped icon without any letters. No text, no numbers.""",[])
q("gunluk_yasam","görselli","kolay",
"Bir oto tamircisi, aracın aküsünü değiştirirken kalın lastik eldiven ve koruyucu gözlük takıyor. Aküdeki sıvının kumaşı deldiğini ve cildi yaktığını da çırağına anlatıyor.\n\n**Tamircinin önlem almasına neden olan akü sıvısı için aşağıdakilerden hangisi doğrudur?**",
["Sülfürik asit içeren asidik bir sıvıdır.","Sodyum hidroksit içeren bazik bir sıvıdır.","Tuzlu su olduğu için nötr bir sıvıdır.","Sitrik asit içeren zararsız bir sıvıdır."],
[None,"Sodyum hidroksit lavabo açıcılarda bulunan bir bazdır; akü sıvısı değildir.",
 "Nötr tuzlu su kumaşı delmez, cildi yakmaz; çizimdeki önlemler gereksiz olurdu.",
 "Sitrik asit limonda bulunur ve akü sıvısında yoktur; ayrıca akü sıvısı zararsız değildir."],
"Araç akülerinde sülfürik asit çözeltisi bulunur; bu kuvvetli asit kumaşı aşındırır ve cildi yakar. Çizimde tamircinin eldiven ve gözlük takması, akünün yanındaki aşındırıcı madde işareti bu tehlikeyi gösterir. B seçeneği de kuvvetli ve tehlikeli bir maddeyi verir, ancak sodyum hidroksit bazdır ve akülerde kullanılmaz.","P11")
# 12
CIZ["P12"]=sema(["Süte az\nyoğurt mayası\nkatılır","Maya içindeki\nbakteriler\nçoğalır","Bakteriler süt\nşekerinden\n? üretir","Süt kıvam\nalır, tadı\nekşir"],gen=(6,1.45),w=1.75,h=1.0)
q("surec_siralama","görselli","orta",
"Bir köy kadını, evde yoğurt mayalarken her aşamayı torunu Furkan'a anlatıyor. Furkan da duyduklarını akış şemasına dönüştürüyor ama üçüncü kutudaki maddenin adını hatırlayamıyor.\n\n**Furkan'ın şemasında boş bırakılan yere hangi madde yazılmalıdır?**",
["Laktik asit","Sitrik asit","Asetik asit","Formik asit"],
[None,"Sitrik asit turunçgillerde bulunur; süt bakterileri bunu üretmez.",
 "Asetik asit sirkenin asididir; şarabın ya da meyve suyunun sirkeye dönüşmesiyle oluşur, yoğurt mayalanmasıyla değil.",
 "Formik asit karıncaların ve ısırgan otunun salgısındadır."],
"Akış şemasının son kutusunda sütün ekşidiği belirtilmiştir; ekşi tat bir asidin oluştuğunu gösterir. Yoğurt mayasındaki bakteriler süt şekerini laktik aside dönüştürür; yoğurda ekşi tadını ve kıvamını bu asit verir. C seçeneğindeki asetik asit de mayalanmayla oluşan bir asittir; ancak sirkede bulunur, yoğurtta değil.","P12")
# 13
q("olumsuz_kok","bağlam","kolay",
"Bir mağazanın temizlik bölümünde çalışan Gizem, müşterilere bazik temizlik ürünlerini tanıtan bir broşür hazırlıyor.\n\n**Gizem'in broşürüne aşağıdaki ürünlerden hangisini <u>koymaması</u> gerekir?**",
["Tuz ruhu","Çamaşır suyu","Lavabo açıcı","Arap sabunu"],
[None,"Çamaşır suyu bazik bir temizlik ürünüdür; broşürde yer alabilir.",
 "Lavabo açıcı sodyum hidroksit içeren kuvvetli bazik bir üründür.",
 "Arap sabunu da diğer sabunlar gibi bazik özellik gösterir."],
"Çamaşır suyu, lavabo açıcı ve arap sabunu bazik temizlik ürünleridir; yağları ve kirleri çözme özellikleri bundan kaynaklanır. Tuz ruhu ise hidroklorik asit çözeltisidir; kireç ve pas lekelerini çözmek için kullanılan asidik bir üründür. Adında \"asit\" geçmediği için tuz ruhunun bazik sanılması yaygın bir hatadır.")
# 14
GEM["P14"]=("""Single panel: a small, clean school laboratory bench seen from the front. On the bench there are five identical clear glass beakers in a row, each half-filled with a liquid: (1) pale yellow cloudy lemon juice with a lemon slice floating; (2) clear colorless liquid with a small grape-vinegar bottle shape (a dark glass bottle with a grape-leaf shaped cap, no label text) standing behind it; (3) white foamy soapy water with bubbles on top; (4) clear water with a pile of white salt crystals next to the beaker; (5) dark brown cola-like soft drink with small fizzing bubbles rising. Next to the beakers lie two strips of blue paper and two strips of red paper (test papers), untouched, and a plastic dropper. No text, no numbers, no letters.""",["1","2","3","4","5"])
q("deney_tasarimi","görselli","zor",
"Laboratuvar dersinde Hakan, \"Ekşi tadı olan sıvı besinler asidiktir.\" hipotezini sınamak istiyor. Öğretmeni ona tezgâhtaki maddeleri ve mavi-kırmızı turnusol kâğıtlarını veriyor.\n\n**Hakan'ın hipotezini sınamak için hangi beherlerdeki sıvıları mavi turnusol kâğıdıyla denemesi en uygundur?**",
["1, 2 ve 5","3 ve 4","1, 3 ve 5","2, 4 ve 5"],
[None,"Sabunlu su besin değildir, tuzlu su da ekşi değildir; ikisi de hipotezin kapsamı dışındadır.",
 "Sabunlu su (3) bir besin değildir; hipotezin kapsamı dışındadır.",
 "Tuzlu su (4) ekşi tadı olan bir besin değildir; hipotezi sınamaya katkı vermez."],
"Hipotez ekşi tadı olan sıvı besinler hakkındadır; tezgâhta bu tanıma uyan limon suyu (1), sirke (2) ve kola (5) vardır. Bu sıvılar mavi turnusol kâğıdını kırmızıya çevirirse hipotez desteklenir. Sabunlu su ve tuzlu su ekşi tatlı sıvı besin olmadığı için hipotezin sınanmasına doğrudan katkı yapmaz; bunları ekleyen seçenekler kapsamı karıştırır.","P14")
# 15
q("oncullu","öncüllü","orta",
"Bir gıda mühendisi, öğrencilere bazı besinlerde doğal olarak bulunan asitleri anlatıyor ve şu bilgileri tahtaya yazıyor:\n\nI. Elmanın ekşi tadı malik asitten kaynaklanır.\nII. Sirke, asetik asit içerir.\nIII. Portakal ve mandalinada bulunan asit laktik asittir.\n\n**Mühendisin yazdığı bilgilerden hangileri doğrudur?**",
ONC,["III yanlıştır ama I de doğrudur; II ile birlikte iki doğru vardır.",None,"Portakal ve mandalinada sitrik asit bulunur; III yanlıştır.","I doğrudur, III yanlıştır."],
"Elmanın ekşi tadı malik asitten (I), sirkenin tadı asetik asitten (II) gelir; iki bilgi de doğrudur. Portakal ve mandalina gibi turunçgillerde bulunan asit sitrik asittir; laktik asit ise yoğurt ve ayran gibi süt ürünlerinde bulunur. III'ü doğru sanan öğrenci iki asidin kaynaklarını karıştırmıştır.",sira=True,dogru="I ve II")
# 16
CIZ["P16"]=tablo(["Belirti / durum","Kullanılan madde","Maddenin grubu"],[["Mide ekşimesi","mide ilacı (antiasit)","bazik"],["Lavabonun tıkanması","lavabo açıcı","bazik"],["Musluktaki kireç","sirke","asidik"],["Çaydaki demin koyuluğu","limon","asidik"]],gen=(5.6,2.2))
q("neden_sonuc","tablolu","zor",
"Irmak, evde karşılaşılan bazı sorunları ve bunlar için kullanılan maddeleri tabloya yazıyor. Mide ekşimesi satırına baktığında, sorunun kaynağı ile kullanılan maddenin grubu arasında bir bağ kurmak istiyor.\n\n**Mide ekşimesinde bazik bir ilaç kullanılmasının nedeni aşağıdakilerden hangisidir?**",
["Mide ekşimesine midedeki asit neden olur ve bazlar asidin etkisini azaltır.","Bazik ilaç mideye yeni asit ekleyerek sindirimi hızlandırır.","Mide ekşimesine midedeki baz neden olur ve ilaç bazı artırır.","Bazik ilaç mideyi kaplayarak yemek borusunu tıkar."],
[None,"Bazik bir madde asit eklemez; tersine asidin etkisini azaltır.",
 "Mide özsuyu bazik değil, hidroklorik asit içerdiği için asidiktir.",
 "İlacın etkisi kimyasal bir etkidir; yemek borusunu tıkamak gibi bir görevi yoktur."],
"Tabloda mide ekşimesi için kullanılan maddenin bazik olduğu görülür. Mide ekşimesi, mide özsuyundaki hidroklorik asidin fazlalaşması ya da yemek borusuna kaçmasıyla hissedilir. Bazik ilaç, asitle tepkimeye girerek asidin etkisini azaltır; C seçeneğini işaretleyen öğrenci mide özsuyunun asidik olduğunu bilmemektedir.","P16")
# 17
GEM["P17"]=("""Single panel: a bathroom sink seen from the front at counter level. The basin is partly filled with standing grey water because the drain is clogged; a cut-away view below the sink shows the U-shaped drain pipe, and inside the pipe there is a dark clump of tangled hair and yellowish grease blocking it. On the counter beside the sink stands a plastic bottle of drain cleaner (plain bottle with a child-proof cap, a simple corrosion hazard diamond icon without letters) and a pair of yellow rubber gloves. No people, no text, no numbers.""",[])
q("gunluk_yasam","görselli","orta",
"Kuzey'in babası, banyodaki tıkanmış lavaboyu açmak için marketten bir lavabo açıcı alıyor. Tesisatçı, borudaki tıkanıklığı oluşturan maddeleri göstererek bu ürünün işe yarayacağını söylüyor.\n\n**Tesisatçının lavabo açıcıyı uygun bulmasının nedeni hangisidir?**",
["Lavabo açıcı bazik olduğu için saç ve yağ birikintisini çözer.","Lavabo açıcı asidik olduğu için borudaki kireci çözer.","Lavabo açıcı nötr olduğu için boruya zarar vermeden suyu iter.","Lavabo açıcı bazik olduğu için boruyu genişletir."],
[None,"Tıkanıklık kireçten değil saç ve yağdan oluşmuştur; ayrıca lavabo açıcı asidik değil baziktir.",
 "Lavabo açıcılar sodyum hidroksit içeren kuvvetli bazlardır; nötr değildir.",
 "Bazlar boru çapını değiştirmez; etkileri tıkanıklığı oluşturan maddeler üzerinedir."],
"Çizimdeki kesitte borunun saç ve yağ birikintisiyle tıkandığı görülür. Lavabo açıcılar sodyum hidroksit gibi kuvvetli bazlar içerir; bazlar yağları ve saç gibi organik maddeleri çözer. B seçeneği güçlü bir çeldiricidir: asitler kireci çözer, ama bu tıkanıklık kireçten değildir ve lavabo açıcı asidik değildir.","P17")
# 18
q("dy_dizisi","öncüllü","orta",
"Lale, asit ve bazların günlük yaşamdaki örnekleriyle ilgili aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendiriyor:\n\n• Gazlı içecekler karbonik asit içerir.\n• Kabartma tozu asidik bir maddedir.\n• Sönmüş kireç bazik özellik gösterir.\n• Yoğurt bazik bir besindir.\n\n**Lale'nin tüm ifadeleri doğru değerlendirdiği sıralama hangisidir?**",
["D, Y, D, Y","D, D, Y, Y","Y, Y, D, D","D, Y, Y, Y"],
[None,"Kabartma tozu bazik, sönmüş kireç de baziktir; ikinci ve üçüncü ifadeler ters değerlendirilmiştir.",
 "Gazlı içecekler gerçekten karbonik asit içerir; ilk ifade doğrudur. Yoğurt ise laktik asit içerir.",
 "Sönmüş kireç (kalsiyum hidroksit) bazdır; üçüncü ifade doğrudur."],
"Gazlı içeceklere eklenen karbon dioksit suyla karbonik asit oluşturur; ilk ifade doğrudur. Kabartma tozu sodyum bikarbonat içerdiği için baziktir; ikinci ifade yanlıştır. Sönmüş kireç badana ve toprak düzenlemede kullanılan bir bazdır (D); yoğurt ise laktik asit içerdiği için asidiktir (Y).")
# 19
CIZ["P19"]=renk_tablo(["Madde","Mavi turnusol","Kırmızı turnusol"],[["K","renk:kırmızı","renk:kırmızı"],["L","renk:mavi","renk:mavi"],["M","renk:mavi","renk:kırmızı"]],ilk_gen=1.4,gen_h=1.9)
q("deney_yorumlama","tablolu","kolay",
"Bir kimya öğretmeni K, L ve M kaplarına sirke, sabunlu su ve şekerli su koyuyor; hangisinin hangi kapta olduğunu söylemiyor. Nehir, her sıvıyı mavi ve kırmızı turnusol kâğıdıyla deneyip kâğıtların son renklerini tabloya işliyor.\n\n**Nehir'in tablosuna göre kaplardaki sıvılar hangi seçenekte doğru eşleştirilmiştir?**",
["K: sirke, L: sabunlu su, M: şekerli su","K: sabunlu su, L: sirke, M: şekerli su","K: sirke, L: şekerli su, M: sabunlu su","K: şekerli su, L: sabunlu su, M: sirke"],
[None,"Asit ile baz yer değiştirmiştir; mavi turnusolü kırmızıya çeviren K asidiktir, sabunlu su olamaz.",
 "L'de kırmızı turnusol maviye dönmüştür; L baziktir, nötr şekerli su olamaz.",
 "M'de iki kâğıt da rengini korumuştur; M nötrdür, sirke olamaz."],
"Tabloda K'de mavi turnusol kırmızıya dönmüştür; K asidiktir ve sirkedir. L'de kırmızı turnusol maviye dönmüştür; L baziktir ve sabunlu sudur. M'de iki kâğıt da başlangıç rengini korumuştur; M nötr olan şekerli sudur. C seçeneği, L ile M'deki renk değişimini dikkatle okumayan öğrencinin seçimidir.","P19")
# 20
GEM["P20"]=("""Two panels side by side showing the same garden vegetable bed in cross-section. Panel 1 (left): a gardener (adult, gardening gloves, seen from the side) is spreading white powdered lime from a bag with a small shovel onto dark brown soil; the soil cross-section below shows a few weak, yellowish lettuce seedlings with small roots. Panel 2 (right): the same bed some weeks later, with healthy, large, dark green lettuce plants growing in the soil; a thin pale layer mixed into the topsoil is visible in the cross-section. No text, no numbers, no arrows.""",["1","2"])
q("neden_sonuc","görselli","zor",
"Bir ziraat mühendisi, çiftçi Oğuz'a toprak analizi sonucunu açıklıyor: \"Toprağınız fazla asidik, marul bu toprakta iyi gelişmiyor.\" Oğuz mühendisin önerisini uyguluyor ve haftalar sonra sonuç değişiyor.\n\n**Mühendisin önerdiği uygulamanın neden işe yaradığı aşağıdakilerden hangisinde doğru açıklanmıştır?**",
["Toprağa serpilen kireç bazik olduğu için toprağın asitliğini azaltmıştır.","Toprağa serpilen kireç asidik olduğu için toprağın bazlığını azaltmıştır.","Kireç toprağı kuruttuğu için kökler daha hızlı büyümüştür.","Kireç bitkinin yapraklarını kapladığı için zararlılar uzaklaşmıştır."],
[None,"Sorun toprağın bazik değil asidik olmasıdır; ayrıca kireç asidik değil baziktir.",
 "Kirecin etkisi toprağın asitliğini değiştirmesidir; kurutma bu iyileşmeyi açıklamaz.",
 "Çizimde kireç yapraklara değil toprağa serpilmiş ve toprağa karışmıştır."],
"Birinci çizimde bahçıvan toprağa beyaz kireç tozu serper; ikinci çizimde aynı topraktaki marullar sağlıklı gelişmiştir. Tarımda kullanılan kireç bazik bir maddedir; asidik toprağa karıştırıldığında toprağın asitliğini azaltır. B seçeneği, kirecin hangi gruptan olduğunu karıştıran öğrencinin seçimidir.","P20")
# 21
q("siniflandirma","uzun şıklı","kolay",
"Okul kantininde satılan ürünleri inceleyen Pelin, ekşi tadı olan yiyecek ve içeceklerden bir liste yapıyor.\n\n**Aşağıdakilerden hangisi Pelin'in listesine girmeye en uygun ürünlerden oluşmaktadır?**",
["Limonata, ayran, elma, gazlı içecek","Limonata, kek, simit, gazlı içecek","Ayran, süt, su, elma","Elma, çikolata, tost, limonata"],
[None,"Kek ve simit ekşi tatlı değildir; listeye uygun değildir.",
 "Süt ve su ekşi değildir; süt hafif asidik olsa da ekşi tatlı bir ürün olarak sayılmaz.",
 "Çikolata ve tost ekşi tatlı ürünler değildir."],
"Limonata sitrik asit, ayran laktik asit, elma malik asit, gazlı içecek karbonik asit içerir; dördünün de tadı ekşi ya da ekşimsidir. Diğer seçeneklerde kek, simit, çikolata, tost, su ve süt gibi ekşi tadı olmayan ürünler bulunur. C seçeneği ayran ve elmayı içerdiği için çekicidir, ama süt ve su listeye uymaz.")
# 22
CIZ["P22"]=agac(["Çamaşır suyu bazik bir temizlik maddesidir.","Ekşi tadı olan meyvelerde asit bulunur.","Mide ilaçlarının çoğu asidik maddelerdir."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P22",kurgu="KG1",
 k="Mahalle eczanesinin vitrinindeki ağaç oyununda Rüzgâr 1. çıkışa, Asude 6. çıkışa ulaşıyor. Eczacı, ikisinin yalnız iki ifadede farklı karar verdiğini fark ediyor.\n\n**Rüzgâr ile Asude'nin farklı karar verdiği ifadeler için hangisi doğrudur?**",
 s=["I'de Rüzgâr, III'te Asude doğru karar vermiştir.",
 "I'de Asude, III'te Rüzgâr doğru karar vermiştir.",
 "I ve III'te yalnız Rüzgâr doğru karar vermiştir.",
 "I'de Rüzgâr, II'de Asude doğru karar vermiştir."],
 cel=[None,
 "Çamaşır suyunun asidik, mide ilaçlarının da asidik olduğu sanılmıştır; iki karar ters değerlendirilmiştir.",
 "Mide ilaçlarının asidik olduğunu söyleyen III. ifade doğru sanılmıştır; bu ilaçlar baziktir.",
 "II. ifadeye ikisi de D demiştir; ekşi meyvelerle ilgili kararları aynıdır."],
 coz="1. çıkışın yolu D, D, D; 6. çıkışın yolu Y, D, Y'dir. İkisi I ve III. ifadelerde farklı karar vermiştir. Çamaşır suyu bazik olduğundan I doğrudur; D diyen Rüzgâr doğru karar vermiştir. Mide ilaçlarının çoğu bazik olduğundan III yanlıştır; Y diyen Asude doğru karar vermiştir.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 23
q("karar_tasarim","bağlam","orta",
"Bir lokantanın mutfağında çalışan Selin, fırın tepsilerindeki yanmış yağ lekelerini çıkarmak, ayrıca bulaşık makinesinin içindeki kireç birikintisini temizlemek istiyor. Elinde iki ürün var: X (bazik yağ çözücü) ve Y (asidik kireç çözücü).\n\n**Selin'in iki işte kullanacağı ürünler hangi seçenekte doğru verilmiştir?**",
["Yağ lekesi: X — Kireç: Y","Yağ lekesi: Y — Kireç: X","Yağ lekesi: X — Kireç: X","Yağ lekesi: Y — Kireç: Y"],
[None,"Ürünler ters eşleştirilmiştir; yağı bazlar, kireci asitler çözer.",
 "Bazik yağ çözücü kirece etki etmez; kireç için asidik ürün gerekir.",
 "Asidik kireç çözücü yağ lekesini çözmede etkili değildir."],
"Bazlar yağları çözme özelliğine sahiptir; bu nedenle fırın tepsisindeki yağ lekesi için bazik X kullanılır. Kireç ise asidik maddelerle tepkimeye girerek çözülür; makinedeki kireç için asidik Y uygundur. B seçeneği iki ürünün görevlerini karıştıran öğrencinin seçimidir. (İki ürün asla birbirine karıştırılmamalıdır.)")
# 24
CIZ["P24"]=cubuklar(["Limon\nsuyu","Sirke","Portakal\nsuyu","Domates\nsuyu","Süt"],[48,50,12,4,0],"Çözünen kireç (mg)",renk="#ffcc80",ylim=(0,60),gen=(5,2.9))
q("veri_yorumlama","grafikli","zor",
"Tuna, eşit kütlede beş kireç parçasını eşit hacimde beş farklı sıvıya koyuyor. Bir gün sonra her parçanın ne kadarının çözündüğünü ölçüp grafiğe geçiriyor (temsilî veriler).\n\n**Tuna'nın grafiğine dayanarak aşağıdakilerden hangisi söylenebilir?**",
["Kireç temizliğinde sirke, portakal suyundan daha uygundur.","Domates suyu kireci hiç çözmediği için baziktir.","Süt kireci çözmediği için asidik bir besindir.","Asidik sıvıların hepsi kireci aynı miktarda çözer."],
[None,"Domates suyu 4 mg kireç çözmüştür; az da olsa asidik etki gösterir, bazik değildir.",
 "Süt kireci çözmemiştir; bu, sütün belirgin asidik etki göstermediğini düşündürür, asidik olduğunu göstermez.",
 "Grafikte asidik sıvıların çözdüğü kireç miktarları birbirinden çok farklıdır (4-50 mg)."],
"Grafikte sirke 50 mg, limon suyu 48 mg, portakal suyu 12 mg kireç çözmüştür. Aynı sürede çok daha fazla kireç çözen sirke ve limon suyu, çaydanlık kirecini temizlemek için daha uygundur. B seçeneği güçlü bir çeldiricidir; ancak domates suyu az da olsa kireç çözmüştür ve bu onun bazik olduğunu değil, hafif asidik olduğunu gösterir.","P24")
# 25
def _etiket(ax):
    ax.add_patch(FancyBboxPatch((0,0),6,3.9,boxstyle="round,pad=.08",fc="#f1f8e9",ec="#33691e",lw=1.6))
    ax.text(3,3.5,"PARLAK BANYO TEMİZLEYİCİ",ha="center",va="center",fontsize=11.5,weight="bold",color="#1b5e20")
    for i,(b,m) in enumerate([("İçindekiler:","su, sitrik asit, koku verici"),("Kullanım:","musluk ve fayanstaki kireç lekeleri"),("Uyarı:","Mermer yüzeylere uygulamayınız.")]):
        y=2.75-i*.95; ax.add_patch(Rectangle((.2,y-.38),5.6,.78,fc="white",ec="#9e9d24",lw=.9)); ax.text(.35,y,b,ha="left",va="center",fontsize=9.5,weight="bold"); ax.text(1.95,y,m,ha="left",va="center",fontsize=9.2)
    ax.set_xlim(-.2,6.2); ax.set_ylim(-.2,4.1); ax.axis("off")
CIZ["P70"]=(_etiket,(4.8,2.9))
q("gunluk_yasam","görselli","kolay",
"Mermer tezgâhlı bir banyoyu temizleyecek olan Ozan, marketten aldığı temizleyicinin etiketini okuyor. Fayanslarda rahatça kullanılan ürün için mermerle ilgili bir uyarı yazıldığını görünce bunun nedenini merak ediyor.\n\n**Üreticinin etikete bu uyarıyı koymasının nedeni hangisidir?**",
["Ürünün içerdiği asidin mermeri aşındırması","Ürünün içerdiği bazın mermeri lekelemesi","Ürünün yalnız yağ lekelerine etki etmesi","Üründeki suyun mermeri zamanla çözmesi"],
[None,"Ürünü bazik sanmıştır; içindekiler bölümünde yazan madde bir asittir.",
 "Kullanım bölümünü okumamıştır; ürün yağ için değil kireç lekeleri için üretilmiştir.",
 "Etkiyi suya bağlamıştır; mermer tezgâhlar suyla her gün temas ettiği hâlde aşınmaz."],
"Etikette ürünün sitrik asit içerdiği yazılıdır; bu yüzden ürün asidiktir ve kireç lekelerini çözer. Mermer de kirece benzer bir maddeden oluşur, asit onunla tepkimeye girip yüzeyini aşındırır ve matlaştırır. Fayans yüzeyi bu asitten etkilenmediği için uyarı yalnız mermer için yazılmıştır.","P70",kurgu="KG17",islev="Öğrenci ürünün içeriği ve kullanım yeri bilgisini yalnız görselden alır.")
# 26
q("hata_bulma","bağlam","orta",
"Poyraz, sınıf panosu için hazırladığı afişe şu cümleleri yazıyor:\n(1) \"Yoğurt ve ayranın ekşi tadı laktik asitten gelir.\"\n(2) \"Bazlar acı tatlıdır; bu yüzden hiçbir bazı ağzımıza almayız, diş macunu da asittir.\"\n(3) \"Sirke, kireç lekelerini temizlemek için kullanılabilir.\"\n\n**Poyraz'ın afişindeki bilimsel hata hangi cümlededir ve nasıl düzeltilmelidir?**",
["2. cümlede; diş macunu hafif bazik bir maddedir.","1. cümlede; yoğurdun ekşi tadı sitrik asitten gelir.","3. cümlede; sirke bazik olduğu için kireci çözemez.","2. cümlede; bazlar ekşi tatlıdır."],
[None,"Yoğurdun ekşi tadı laktik asitten gelir; 1. cümle doğrudur.",
 "Sirke asidiktir ve kireci çözer; 3. cümle doğrudur.",
 "Ekşi tat asitlerin özelliğidir; bazların tadı acımsıdır."],
"Birinci cümle doğrudur: yoğurt ve ayranda laktik asit vardır. Üçüncü cümle de doğrudur: sirke asidiktir ve kireçle tepkimeye girer. İkinci cümlede diş macununun asit olduğu yazılmıştır; oysa diş macunu hafif baziktir ve ağza alınan bazik ürünlere örnektir. D seçeneği hatanın yerini doğru bulup yanlış bir düzeltme önerir.")
# 27
CIZ["P27"]=tablo(["Ürün","İçerdiği asit/baz","Kullanım amacı"],[["Limon tuzu","sitrik asit","yemeklere ekşilik"],["Karbonat","sodyum bikarbonat","hamuru kabartma"],["Sirke","asetik asit","salata sosu"],["Kireç kaymağı","kalsiyum hidroksit","badana"],["Gazoz","karbonik asit","içecek"]],gen=(5.8,2.4))
q("karsilastirma","tablolu","zor",
"Bir market zincirinin ürün sorumlusu Sude, beş ürünün içerik ve kullanım bilgilerini tabloda topluyor ve ürünleri raflara dağıtmadan önce gruplamak istiyor.\n\n**Tablodaki ürünlerin asit-baz grupları için aşağıdakilerden hangisi doğrudur?**",
["Ürünlerin üçü asidik, ikisi baziktir.","Ürünlerin dördü asidik, biri baziktir.","Ürünlerin ikisi asidik, üçü baziktir.","Yiyecek olarak kullanılan ürünlerin hepsi asidiktir."],
[None,"Karbonat (sodyum bikarbonat) baziktir; dört asidik ürün yoktur.",
 "Asidik ürünler limon tuzu, sirke ve gazozdur; üç tanedir.",
 "Karbonat yiyeceklerde (hamurda) kullanılır ama baziktir; genelleme yanlıştır."],
"Tabloda limon tuzu (sitrik asit), sirke (asetik asit) ve gazoz (karbonik asit) asidiktir; karbonat (sodyum bikarbonat) ve kireç kaymağı (kalsiyum hidroksit) baziktir. Böylece üç asidik ve iki bazik ürün vardır. D seçeneği güçlü bir çeldiricidir: karbonat da mutfakta hamur için kullanılır ama bazik olduğu için genellemeyi bozar.","P27")
# 28
GEM["P28"]=("""Two panels side by side, a dentist's office setting. Panel 1 (left): a large, clear educational cross-section model of a single human tooth, with a white outer enamel layer; on the surface of the enamel there are small dark pits and a few tiny rod-shaped bacteria drawn as simple shapes next to a small leftover piece of sugary candy. Panel 2 (right): a child brushing their teeth at a sink with a toothbrush carrying a white toothpaste stripe, foam visible around the mouth, the child looking at a mirror. No text, no numbers, no arrows.""",["1","2"])
q("neden_sonuc","görselli","zor",
"Diş hekimi Ufuk Bey, sağlık taramasına gelen öğrencilere diş çürümesinin nasıl başladığını bir model üzerinde gösteriyor ve ardından dişlerin neden diş macunuyla fırçalanması gerektiğini anlatıyor.\n\n**Ufuk Bey'in anlatımına göre diş macununun çürümeyi önlemeye katkısı aşağıdakilerin hangisinde doğru açıklanmıştır?**",
["Bakterilerin şekerden ürettiği asitlerin etkisini, diş macunu hafif bazik olduğu için azaltır.","Diş macunu asidik olduğu için bakterileri öldürür ve mineyi güçlendirir.","Diş macunu nötr olduğu için ağızdaki asitlerle hiçbir etkileşime girmez.","Diş macunu kuvvetli bir baz olduğu için diş minesini çözerek temizler."],
[None,"Diş macunu asidik değildir; asidik bir madde mineyi daha da aşındırırdı.",
 "Diş macunu nötr değil hafif baziktir; ağızdaki asitlerin etkisini azaltır.",
 "Diş macunu kuvvetli değil hafif bazdır ve mineyi çözmez; mineyi asitlerin etkisinden korur."],
"Birinci çizimde şeker kalıntısının yanında bakteriler ve mine yüzeyindeki çukurlar görülür; bakteriler şekerden asit üretir ve bu asit mineyi aşındırır. İkinci çizimde gösterilen fırçalamada kullanılan diş macunu hafif baziktir; ağızdaki asitlerin etkisini azaltır. B seçeneği güçlü bir çeldiricidir; oysa asidik bir madde mineyi korumaz, aşındırır.","P28")
# 29
q("olumsuz_kok","uzun şıklı","orta",
"Bir çevre gönüllüsü, mahalledeki kadınlara evde kullanılan asit ve bazlarla ilgili kısa bir bilgilendirme yapıyor.\n\n**Gönüllünün aşağıdaki açıklamalarından hangisi <u>yanlıştır</u>?**",
["Çamaşır suyu, asidik özelliği sayesinde lekeleri çıkarır.","Sabun bazik özelliği sayesinde ellerdeki yağı temizler.","Sirke, asidik özelliği sayesinde musluklardaki kireci çözer.","Kabartma tozu bazik bir madde olarak hamur işlerinde kullanılır."],
[None,"Sabun baziktir ve yağları çözer; açıklama doğrudur.",
 "Sirke asidiktir ve kireçle tepkimeye girer; açıklama doğrudur.",
 "Kabartma tozu (sodyum bikarbonat) baziktir ve hamuru kabartmak için kullanılır; açıklama doğrudur."],
"Sabun ve kabartma tozu bazik, sirke ise asidik maddelerdir ve seçeneklerdeki kullanım açıklamaları doğrudur. Çamaşır suyu ise asidik değil bazik bir temizlik maddesidir; bu nedenle çamaşır suyuyla ilgili açıklama yanlıştır. Çamaşır suyunun güçlü ve tehlikeli bir madde olması, onun asit sanılmasına yol açan yaygın bir yanılgıdır.")
# 30
CIZ["P30"]=kartlar([("1","Domates"),("2","Çamaşır sodası"),("3","Turşu suyu"),("4","Kireç suyu"),("5","Ayran"),("6","Yağ çözücü")],sutun=3,gen=(5,2.4),h=.75,renk="#e8eaf6",kenar="#3949ab")
q("siniflandirma","görselli","orta",
"Taylan, \"asit-baz hafıza oyunu\" için kartlar hazırlıyor. Oyunda asidik bir maddeyle bazik bir madde eşleştirilince puan kazanılıyor.\n\n**Taylan'ın kartlarından oluşturulan hangi üç eşleşmenin hepsi puan kazandırır?**",
["1-2, 3-4, 5-6","1-3, 2-4, 5-6","1-5, 2-6, 3-4","2-4, 3-5, 1-6"],
[None,"1-3 eşleşmesinde domates ve turşu suyunun ikisi de asidiktir; 2-4'te ikisi de baziktir.",
 "1-5'te domates ve ayran asidik, 2-6'da çamaşır sodası ve yağ çözücü baziktir; iki eşleşme puan kazandırmaz.",
 "2-4 eşleşmesindeki maddelerin ikisi de, 3-5 eşleşmesindekilerin ikisi de aynı gruptandır."],
"Kartlardaki domates (1), turşu suyu (3) ve ayran (5) asidik; çamaşır sodası (2), kireç suyu (4) ve yağ çözücü (6) baziktir. Puan için her eşleşmede bir asidik, bir bazik madde bulunmalıdır; 1-2, 3-4 ve 5-6 eşleşmelerinin hepsi bu koşulu sağlar. Diğer seçeneklerde en az bir eşleşme aynı gruptan iki maddeden oluşur.","P30")
# 31
q("hipotez_sinama","bağlam","zor",
"Umut, \"Temizlik ürünlerinin hepsi baziktir.\" hipotezini kuruyor. Bunu sınamak için evdeki temizlik ürünlerinin etiketlerini okuyor.\n\n**Umut'un bulduğu aşağıdaki etiket bilgilerinden hangisi onun hipotezini çürütür?**",
["Kireç çözücü: \"İçindekiler: hidroklorik asit\"","Bulaşık deterjanı: \"Bazik yüzey aktif maddeler içerir\"","Çamaşır suyu: \"İçindekiler: sodyum hipoklorit, sodyum hidroksit\"","Yağ çözücü: \"İçindekiler: potasyum hidroksit\""],
[None,"Bazik içerik hipotezle uyumludur; onu çürütmez.",
 "Sodyum hidroksit bir bazdır; bu etiket hipotezi destekler.",
 "Potasyum hidroksit bir bazdır; bu etiket de hipotezle uyumludur."],
"Bir genellemeyi çürütmek için ona uymayan tek bir örnek yeterlidir. Hidroklorik asit içeren kireç çözücü, asidik bir temizlik ürünüdür; \"hepsi baziktir\" hipotezini çürütür. Diğer etiketlerde bazik maddeler bulunur; bu örnekler ne kadar çok olsa da hipotezi kanıtlamaz, yalnızca onunla uyumludur.")
# 32
GEM["P32"]=("""Single panel: a cosy home kitchen. A grandmother is pouring a few drops of lemon juice from a squeezed lemon half into a glass of dark red-brown Turkish tea in a tulip-shaped tea glass; next to it on a small plate is a slice of lemon. Another identical tea glass without lemon stands next to it for comparison: the tea with lemon is visibly lighter in colour (more orange-yellow) than the dark red tea without lemon. A child watches with interest. No text, no numbers.""",[])
q("deney_yorumlama","görselli","orta",
"Akşam çayında Yiğit, babaannesinin çayına limon sıkmasını izliyor ve yan yana duran iki bardağı karşılaştırıyor.\n\n**Yiğit'in bardaklar arasında gördüğü fark ve bunun nedeni hangi seçenekte doğru verilmiştir?**",
["Limonlu çayın rengi açılmıştır; limondaki asit çaydaki renkli maddeleri etkilemiştir.","Limonlu çayın rengi koyulaşmıştır; limondaki baz çayı demlemiştir.","Limonlu çayın rengi açılmıştır; limon çayın sıcaklığını düşürmüştür.","İki çay aynı renktedir; limon yalnız tadı değiştirmiştir."],
[None,"Limon bazik değil asidiktir; ayrıca çizimdeki limonlu çay daha açık renklidir.",
 "Birkaç damla limonun sıcaklığı düşürmesi rengi açmaz; renk değişimine asit neden olur.",
 "Çizimdeki iki bardağın rengi açıkça farklıdır."],
"Çizimde limon damlatılan çay, yanındaki limonsuz çaydan daha açık turuncu renktedir. Limon sitrik asit içerir; çayın içindeki bazı renkli maddeler asitle karşılaşınca rengi açılır. C seçeneği rengin açıldığını doğru gözlemler ama nedeni yanlış açıklar; birkaç damla limon sıcaklığı belirgin biçimde değiştirmez.","P32")
# 33
q("varsayim","uzun şıklı","zor",
"Pastacı Zehra Hanım, kek hamuruna kabartma tozu yerine yanlışlıkla aynı miktarda sofra tuzu koyuyor.\n\n**Bu durumda aşağıdakilerden hangisinin gerçekleşmesi beklenir?**",
["Kek yeterince kabarmaz; çünkü hamuru kabartan bazik madde eklenmemiştir.","Kek daha çok kabarır; çünkü tuz bazik olduğu için daha çok gaz çıkarır.","Kek normal kabarır; çünkü tuz ile kabartma tozu aynı gruptandır.","Kek ekşi olur; çünkü tuz asidik bir maddedir."],
[None,"Sofra tuzu bazik değil nötrdür; gaz çıkarmaz.",
 "Kabartma tozu bazik, sofra tuzu nötrdür; aynı grupta değildir.",
 "Sofra tuzu asidik değil nötrdür; keki ekşitmez."],
"Kabartma tozu sodyum bikarbonat içeren bazik bir maddedir; pişerken gaz oluşturarak hamuru kabartır. Sofra tuzu ise nötr bir maddedir ve bu işi yapamaz; kek yeterince kabarmaz. C seçeneğini seçen öğrenci, ikisinin de beyaz toz olmasına bakarak aynı gruptan olduklarını sanmıştır.")
# 34
CIZ["P34"]=tablo(["Ürün","Kaynağı","İçerdiği madde"],[["1","turunçgiller","sitrik asit"],["2","pişirilip söndürülmüş kireç taşı","kalsiyum hidroksit"],["3","hidrojen klorürün sudaki çözeltisi","hidroklorik asit"],["4","maden (soda) yatakları","sodyum bikarbonat"]],gen=(5.8,2.1))
q("eslestirme","tablolu","orta",
"Bir müze rehberi, \"Doğadan evimize asitler ve bazlar\" sergisinde dört ürünün kaynağını ve içerdiği maddeyi tabloyla tanıtıyor. Ziyaretçilerden bu ürünlerin evde ne işe yaradığını bulmalarını istiyor.\n\n**Tablodaki 1, 2, 3 ve 4 numaralı ürünlerin kullanım alanları sırasıyla hangi seçenekte doğru verilmiştir?**",
["Limonata yapımı — Duvar badanası — Kireç ve pas çözme — Hamur kabartma","Duvar badanası — Limonata yapımı — Hamur kabartma — Kireç ve pas çözme","Kireç ve pas çözme — Duvar badanası — Limonata yapımı — Hamur kabartma","Limonata yapımı — Kireç ve pas çözme — Duvar badanası — Hamur kabartma"],
[None,"İlk iki ürünün ve son iki ürünün kullanımları yer değiştirmiştir.",
 "Sitrik asit içeceklerde, hidroklorik asit temizlikte kullanılır; bu iki uç ters eşleşmiştir.",
 "Kalsiyum hidroksit (sönmüş kireç) badanada, hidroklorik asit kireç-pas çözmede kullanılır; ikisi yer değiştirmiştir."],
"Tabloda 1. ürün sitrik asit içerir ve limonata gibi içeceklerde kullanılır. 2. ürün sönmüş kireçtir (kalsiyum hidroksit) ve duvar badanasında kullanılır; 3. ürün tuz ruhudur (hidroklorik asit) ve kireç-pas çözmede kullanılır. 4. ürün karbonattır (sodyum bikarbonat) ve hamuru kabartır. D seçeneğini işaretleyen öğrenci adında \"kireç\" geçen ifadeleri birbirine bağlamıştır.","P34")
# 35
GEM["P35"]=("""Single panel: a supermarket shelf seen straight from the front, two shelves. Top shelf (food section): a glass jar of pickled cucumbers in liquid, a carton of buttermilk (plain white carton with a drawing of a glass), a bag of green apples, a bottle of grape vinegar (dark glass, grape cluster drawing on the plain label). Bottom shelf (cleaning section): a bottle of bleach (white plastic jug with a simple blue drop drawing), a bar of olive-oil soap, a jar of drain-opener granules with a corrosion hazard diamond icon (no letters), a spray bottle of glass cleaner with blue liquid. Each item clearly separated. No text, no numbers, no letters on any label.""",["Üst raf: 1 turşu · 2 ayran · 3 elma · 4 sirke","Alt raf: 5 çamaşır suyu · 6 sabun · 7 lavabo açıcı · 8 cam temizleyici"])
q("karsilastirma","görselli","kolay",
"Bir alışveriş merkezindeki fen etkinliğinde Zeynep, market rafındaki ürünlere bakarak bir genelleme yapıyor: \"Bu rafta üst sıradaki ürünler asidik, alt sıradakiler baziktir.\"\n\n**Zeynep'in genellemesi hakkında aşağıdakilerden hangisi doğrudur?**",
["Doğrudur; üsttekiler asit içerir, alttakiler baziktir.","Yanlıştır; çünkü ayran bazik bir içecektir.","Yanlıştır; çünkü sirke bazik bir temizlik ürünüdür.","Yanlıştır; çünkü çamaşır suyu asidik bir üründür."],
[None,"Ayran laktik asit içerir; asidiktir.",
 "Sirke asetik asit içerir ve asidiktir; ayrıca rafta besin bölümündedir.",
 "Çamaşır suyu bazik bir temizlik ürünüdür."],
"Üst raftaki turşu, ayran, elma ve sirke asit içeren besinlerdir; tatları da ekşidir. Alt raftaki çamaşır suyu, sabun, lavabo açıcı ve cam temizleyici bazik ürünlerdir. Bu nedenle Zeynep'in genellemesi bu raf için doğrudur; D seçeneği çamaşır suyunun tehlikeli olmasını asitlikle karıştıran yaygın bir yanılgıya dayanır.","P35")
# 36
q("oncullu","öncüllü","zor",
"Bir sağlık köşesi panosunda vücudumuzla ilgili şu bilgiler yer alıyor:\n\nI. Mide özsuyundaki hidroklorik asit, besinlerle gelen mikropların çoğunu öldürür.\nII. Uzun süre koşan bir sporcunun kaslarında laktik asit birikebilir.\nIII. Tükürük çok asidik olduğu için dişleri her zaman korur.\n\n**Panodaki bilgilerden hangileri bilimsel olarak doğrudur?**",
ONC,["II de doğrudur; yorulan kaslarda laktik asit oluşabilir.",None,"III yanlıştır; çok asidik bir sıvı dişleri korumaz, mineyi aşındırır.","I doğru, III yanlıştır; II'nin yanında I de olmalıdır."],
"Mide özsuyundaki hidroklorik asit mikropları öldürür (I). Yoğun egzersizde oksijen yetersiz kalınca kaslarda laktik asit oluşabilir (II). Tükürük ise çok asidik değildir; neredeyse nötrdür ve ağızdaki asitlerin etkisini azaltmaya yardımcı olur. Çok asidik bir sıvı dişleri korumaz, mineyi aşındırır; III yanlıştır.",sira=True,dogru="I ve II")
# 37
CIZ["P71"]=ciftcubuk(["X ürünü","Y ürünü","Su"],[40,5,5],[5,45,0],"Yağ lekesi","Kireç lekesi","Sökülen leke (mg)",ylim=(0,50))
q("veri_yorumlama","grafikli","orta",
"Bir otelin temizlik sorumlusu, çaydanlıklardaki kireç ile fırın tepsilerindeki yanmış yağ için ayrı ürünler alacaktır. İki ürünü ve suyu eşit süre denetmiş, sökülen leke miktarlarını grafiğe geçirmiştir. Ürünlerden birinin asidik, birinin bazik olduğu bilinmektedir.\n\n**Sorumlu ürünlerle ilgili hangi değerlendirmeyi yapmalıdır?**",
["Y asidiktir ve çaydanlıkta, X baziktir ve tepside kullanılmalıdır.","X asidiktir ve çaydanlıkta, Y baziktir ve tepside kullanılmalıdır.","X asidiktir ve tepside, Y baziktir ve çaydanlıkta kullanılmalıdır.","Y asidiktir ve tepside, X baziktir ve çaydanlıkta kullanılmalıdır."],
[None,"Hem grupları hem sütunları karıştırmıştır; X kireçten yalnız 5 mg sökebilmiştir.",
 "Kullanım yerlerini doğru bulmuş ama kireci bazların, yağı asitlerin çözdüğünü sanmıştır.",
 "Grupları doğru bulmuş ama ürünleri en az leke söktükleri yerlere vermiştir."],
"X yağdan 40 mg, kireçten 5 mg; Y ise kireçten 45 mg, yağdan 5 mg leke sökmüştür. Kireci asidik, yağı bazik temizleyiciler söker; buna göre Y asidik, X baziktir. Kireçli çaydanlık için Y, yağlı tepsi için X seçilmelidir. Suyun iki lekeye de etkisi çok azdır.","P71",kurgu="KG15",islev="Öğrenci ürünlerin iki tür lekeye etkisi bilgisini yalnız görselden alır.")
# 38
q("model_benzetme","bağlam","kolay",
"Sağlık haftasında Öykü, mide asidini bir binanın kapı görevlilerine benzetiyor: \"Görevliler zararlı ziyaretçileri, yani mikropları kapıda durdurur. Sayıları çok artıp koridora taşarlarsa binadakiler rahatsız olur; mide yanması böyledir.\"\n\n**Öykü'nün benzetmesinde bazik mide ilacı neye karşılık gelir?**",
["Fazla görevlilerin bir bölümünü geri çeken yöneticiye","Kapıya yeni görevliler gönderen yöneticiye","Zararlı ziyaretçileri tek tek durduran bir görevliye","Binadaki görevlilerin hepsini işten çıkaran yöneticiye"],
[None,"İlacın asidi artırdığını düşünmüştür; bazik ilaç mideye asit eklemez.",
 "İlaca asidin görevini yüklemiştir; mikropları durduran, benzetmede görevlilerdir.",
 "İlacın mide asidini tümüyle yok ettiğini sanmıştır; asit sindirim ve mikroplar için gereklidir."],
"Benzetmede görevliler mide asidini, koridora taşma ise asidin fazlalığını temsil eder. Bazik mide ilacı fazla asidin bir bölümünün etkisini giderir, asidin tamamını ortadan kaldırmaz. Bu yüzden ilaç, sayısı artan görevlilerin bir bölümünü geri çeken yöneticiye benzer; kalan görevliler işini sürdürür.",kurgu="KG12")
# 39
GEM["P39"]=("""Two panels side by side. Panel 1 (left): an old village house wall being painted white by a man using a wide brush; next to him a metal bucket containing milky white lime wash, the wall half covered with the bright white coat. The man wears gloves and protective glasses. Panel 2 (right): an orchard tree trunk whose lower part is painted white with the same lime wash, a woman painting the trunk with a brush, a bucket of milky white liquid at the foot of the tree. No text, no numbers.""",["1","2"])
q("gunluk_yasam","görselli","orta",
"Köydeki dedesini ziyarete giden Kayra, dedesinin evin duvarlarını badanalarken aynı sütümsü sıvıyla bahçedeki ağaç gövdelerini de boyadığını görüyor. Dedesi bu sıvının hem duvardaki hem de ağaçtaki küf ve böcekleri uzaklaştırdığını anlatıyor.\n\n**Dedenin kullandığı sıvı için aşağıdakilerden hangisi söylenebilir?**",
["Sönmüş kireç içerdiği için bazik özellik gösterir.","Sirke içerdiği için asidik özellik gösterir.","Süt içerdiği için nötr özellik gösterir.","Tuz ruhu içerdiği için asidik özellik gösterir."],
[None,"Sirke berrak bir sıvıdır, badanada kullanılmaz ve duvarı beyaza boyamaz.",
 "Sıvı sütümsü görünür ama süt değildir; badana kireçle yapılır.",
 "Tuz ruhu kireci çözer; badana yapmak yerine duvardaki kireci bozar."],
"İki çizimde de kovadaki sütümsü beyaz sıvı badana için kullanılan kireç suyudur; sönmüş kireç (kalsiyum hidroksit) içerir ve baziktir. Dedenin eldiven ve gözlük kullanması da sıvının cilde ve göze zarar verebileceğini gösterir. C seçeneği sıvının görünüşüne bakarak yapılan bir yanılgıdır.","P39")
# 40
q("deney_tasarimi","uzun şıklı","zor",
"Arda, evde bulunan beş sıvının asidik mi bazik mi olduğunu turnusol kâğıdıyla belirlemek istiyor. Elinde yalnızca mavi turnusol kâğıtları var.\n\n**Arda'nın yalnız mavi turnusol kâğıdıyla yapacağı deney hakkında aşağıdakilerden hangisi doğrudur?**",
["Asidik sıvıları belirleyebilir, ancak bazik ve nötr sıvıları birbirinden ayıramaz.","Bazik sıvıları belirleyebilir, ancak asidik ve nötr sıvıları ayıramaz.","Beş sıvının hepsinin asidik, bazik ya da nötr olduğunu kesin olarak belirleyebilir.","Mavi turnusol kâğıdı hiçbir sıvıda renk değiştirmediği için deney yapılamaz."],
[None,"Mavi turnusol bazik sıvılarda rengini değiştirmez; bazları ayırt etmez.",
 "Bazik ve nötr sıvılarda mavi turnusol aynı kalır; kesin ayrım yapılamaz.",
 "Mavi turnusol asidik sıvılarda kırmızıya döner; deney yapılabilir."],
"Mavi turnusol kâğıdı asidik ortamda kırmızıya döner; bazik ve nötr ortamda ise mavi kalır. Bu nedenle Arda asidik sıvıları belirleyebilir, ama mavi kalan sıvıların bazik mi nötr mü olduğunu anlayamaz. Bu ayrım için kırmızı turnusol kâğıdına da ihtiyaç vardır; C seçeneği tek bir kâğıdın yeteceğini sanan yanılgıya dayanır.")
# 41
CIZ["P41"]=venn(["Sirke","Limon"],["Karbonat"],["Çamaşır suyu","Lavabo açıcı"],"Asidik maddeler","Bazik maddeler")
q("hata_bulma","görselli","orta",
"Berk, asidik ve bazik maddeleri iki kümeli bir şemaya yerleştiriyor. Öğretmeni, şemanın bir yerinde kavramsal bir hata olduğunu söylüyor.\n\n**Berk'in şemasındaki hata aşağıdakilerden hangisidir?**",
["Karbonat kesişime yazılmıştır; oysa bir madde aynı anda hem asidik hem bazik olamaz, karbonat baziktir.","Sirke asidik kümesine yazılmıştır; oysa sirke baziktir.","Çamaşır suyu bazik kümesine yazılmıştır; oysa çamaşır suyu asidiktir.","Lavabo açıcı bazik kümesine yazılmıştır; oysa lavabo açıcı nötrdür."],
[None,"Sirke asetik asit içerir; asidik kümesindeki yeri doğrudur.",
 "Çamaşır suyu baziktir; bazik kümesindeki yeri doğrudur.",
 "Lavabo açıcı sodyum hidroksit içeren kuvvetli bir bazdır; nötr değildir."],
"Şemada sirke ve limon asidik, çamaşır suyu ve lavabo açıcı bazik kümelerdedir; bu yerleşimler doğrudur. Karbonat ise iki kümenin kesişimine yazılmıştır; bu, maddenin hem asidik hem bazik olduğu anlamına gelir. Bir madde ya asidik ya bazik ya da nötrdür; karbonat (sodyum bikarbonat) bazik kümesine yazılmalıdır.","P41")
# 42
q("karar_tasarim","bağlam","kolay",
"Kamp ateşinin başında Ilgaz'ın ayağını bir karınca ısırıyor ve ısırılan yerde yanma hissediliyor. Kamp sorumlusu, karınca salgısının asidik olduğunu hatırlatıp çantadaki maddelerden birini yanmanın hafiflemesi için öneriyor.\n\n**Kamp sorumlusunun önerdiği madde en uygun olarak hangisi olabilir?**",
["Sabunlu su","Limon suyu","Sirke","Gazoz"],
[None,"Limon suyu da asidiktir; asidin etkisini azaltmaz.",
 "Sirke asidiktir; karınca salgısıyla aynı gruptadır, yanmayı azaltmaz.",
 "Gazoz karbonik asit içerir; asidik bir içecektir."],
"Karınca salgısında formik asit bulunur; asidin etkisini azaltmak için hafif bazik bir madde kullanılır. Seçenekler arasında bazik olan tek madde sabunlu sudur. Limon suyu, sirke ve gazoz asidik maddelerdir; yanmayı hafifletmek yerine artırabilirler.")
# 43
CIZ["P43"]=tablo(["Ürün","Mavi turnusol","Kırmızı turnusol","Grup"],[["Sirke","kırmızı","kırmızı","asidik"],["Sabunlu su","mavi","mavi","bazik"],["Şekerli su","mavi","kırmızı","bazik"],["Lavabo açıcı","mavi","mavi","bazik"]],gen=(5.6,2.2))
q("hata_bulma","tablolu","zor",
"Melis, dört ürünü mavi ve kırmızı turnusol kâğıtlarıyla denedikten sonra kâğıtların son renklerini ve ürünlerin gruplarını tabloya yazıyor. Öğretmeni, renklerin doğru gözlendiğini ama bir satırda grubun renklere uymadığını söylüyor.\n\n**Melis'in tablosunda hangi ürünün grubu yanlış yazılmıştır ve doğrusu nedir?**",
["Şekerli su; nötr olmalıdır.","Sabunlu su; nötr olmalıdır.","Lavabo açıcı; asidik olmalıdır.","Sirke; bazik olmalıdır."],
[None,"Sabunlu suda kırmızı turnusol maviye dönmüştür; bazik grubu doğrudur.",
 "Lavabo açıcıda kırmızı turnusol maviye dönmüştür; ürün baziktir.",
 "Sirkede mavi turnusol kırmızıya dönmüştür; asidik grubu doğrudur."],
"Tabloda şekerli suyla denenen mavi turnusol mavi, kırmızı turnusol kırmızı kalmıştır; iki kâğıdın da rengi değişmediğine göre şekerli su nötrdür. Melis ise bu satıra \"bazik\" yazmıştır. Bazik bir sıvı kırmızı turnusolü maviye çevirirdi; sabunlu su ve lavabo açıcı satırlarında bu değişim görülür. Mavi kalan mavi turnusolü \"bazik\" diye okumak, ayraçla ilgili yaygın bir hatadır.","P43")
# 44
GEM["P44"]=("""Single panel: a breakfast table seen from above at a slight angle. On the table: a glass of freshly squeezed orange juice, a bowl of plain yogurt, a small plate of green olives, a few slices of tomato and cucumber, a glass of milk, a boiled egg cut in half, a small bowl of pickles. Each item is distinct and separated. A child's hand is reaching for the orange juice. No text, no numbers, no letters.""",["Portakal suyu · yoğurt · zeytin · domates · süt · yumurta · turşu"])
q("siniflandirma","görselli","orta",
"Kahvaltı sofrasında Eylül, kardeşine sofradaki besinlerden ekşi tadı en belirgin olan iki tanesinin içerdiği asitlerin adlarını soruyor. Sofradaki turşu evde sirkeyle kurulmuştur. Kardeşi portakal suyunu ve turşuyu seçip asitleri söylüyor.\n\n**Kardeşin seçtiği besinler ile içerdikleri asitler hangi seçenekte doğru eşleştirilmiştir?**",
["Portakal suyu: sitrik asit — Turşu: asetik asit","Portakal suyu: asetik asit — Turşu: sitrik asit","Portakal suyu: laktik asit — Turşu: formik asit","Portakal suyu: malik asit — Turşu: hidroklorik asit"],
[None,"Asitler ters eşleştirilmiştir; turunçgillerde sitrik asit bulunur.",
 "Laktik asit süt ürünlerinde, formik asit karıncalarda bulunur.",
 "Hidroklorik asit mide özsuyunda ve tuz ruhunda bulunur; turşuda bulunmaz."],
"Sofradaki portakal suyu turunçgillerden elde edildiği için sitrik asit içerir. Turşu ise sirkeyle kurulmuştur; ekşi tadı sirkedeki asetik asitten gelir. B seçeneği iki asidi yer değiştirerek verir; doğru eşleşmeyi bulmak için her besinin asidini ayrı ayrı bilmek gerekir.","P44")
# 45
q("olumsuz_kok","bağlam","kolay",
"Bir kimya mühendisi, \"Bazlar sadece fabrikalarda kullanılan tehlikeli maddelerdir.\" diyen bir öğrenciye karşı örnekler veriyor.\n\n**Mühendisin vereceği aşağıdaki örneklerden hangisi bu düşünceyi çürütmeye <u>uygun değildir</u>?**",
["Akü sıvısının araçlarda kullanılması","Diş macununun her gün kullanılması","Kabartma tozunun kek yapımında kullanılması","Mide ilacının mide ekşimesinde kullanılması"],
[None,"Diş macunu hafif baziktir ve günlük kullanılır; düşünceyi çürütür.",
 "Kabartma tozu baziktir ve mutfakta güvenle kullanılır; düşünceyi çürütür.",
 "Mide ilacı bazdır ve sağlık amacıyla kullanılır; düşünceyi çürütür."],
"Öğrencinin düşüncesini çürütmek için evde, güvenle kullanılan bazik maddelere örnek verilmelidir. Diş macunu, kabartma tozu ve mide ilacı bu koşulu sağlar. Akü sıvısı ise sülfürik asit içerir; hem baz değildir hem de tehlikeli bir maddedir. Bu örnek öğrencinin düşüncesini çürütmez.")
# 46
CIZ["P72"]=renk_tablo(["Bekleme süresi","0. saat","2. saat","4. saat","6. saat"],[["Mavi turnusolün rengi","renk:mavi","renk:mavi","renk:kırmızı","renk:kırmızı"],["Karışımın kıvamı","Akışkan","Akışkan","Koyulaşmış","Kıvamlı"]],ilk_gen=2.7,gen_h=1.4)
q("deney_yorumlama","tablolu","kolay",
"Köyde yoğurt mayalayan Hira, ılık süte maya kattıktan sonra iki saatte bir karışımdan küçük bir örnek alıp mavi turnusol kâğıdıyla deniyor. Gözlemlerini bir tabloya kaydediyor.\n\n**Hira'nın kayıtları karışımda ne olduğunu gösterir?**",
["Laktik asit oluşmuş ve karışım asidik hâle gelmiştir.","Asetik asit oluşmuş ve karışım sirkeye dönüşmüştür.","Süt giderek bazik hâle geldiği için koyulaşmıştır.","Sütteki asit azaldığı için kâğıdın rengi değişmiştir."],
[None,"Asidin adını karıştırmıştır; asetik asit sirkede, laktik asit yoğurtta bulunur.",
 "Turnusolü ters yorumlamıştır; mavi kâğıt bazik ortamda mavi kalır.",
 "Değişimin yönünü ters kurmuştur; kâğıt başta mavi, sonra kırmızıdır, yani asit artmıştır."],
"Mavi turnusol ilk iki ölçümde rengini korumuş, 4. saatten sonra kırmızıya dönmüştür; bu, karışımın asidik özellik kazandığını gösterir. Yoğurt mayasındaki bakteriler süt şekerinden laktik asit oluşturur. Asit arttıkça karışım ekşir ve koyulaşır; yoğurdun ekşi tadı da bu asitten gelir.","P72",kurgu="KG3",islev="Öğrenci kâğıdın renginin ve kıvamın zamanla değişimi bilgisini yalnız görselden alır.")
# 47
q("gorus_degerlendirme","bağlam","zor",
"Bir televizyon programında üç konuk evde kullanılan maddeler hakkında konuşuyor.\nKonuk 1: \"Limon ekşi olduğu için içinde asit vardır, ama bu asit vücudumuza zarar vermez.\"\nKonuk 2: \"Çamaşır suyu ile tuz ruhu, ikisi de güçlü temizleyici olduğu için aynı gruptandır.\"\nKonuk 3: \"Sabun ve diş macunu gibi her gün kullandığımız bazı maddeler baziktir.\"\n\n**Hangi konukların söyledikleri bilimsel olarak doğrudur?**",
["1 ve 3","Yalnız 2","1 ve 2","2 ve 3"],
[None,"Çamaşır suyu bazik, tuz ruhu asidiktir; 2. konuk yanılmaktadır.",
 "2. konuğun görüşü yanlıştır; güçlü temizleyici olmak aynı grupta olmak demek değildir.",
 "3. konuk haklıdır ama 2. konuk değildir."],
"1. konuk doğrudur: limonda sitrik asit vardır ve besin olarak tüketilen miktarda vücuda zarar vermez. 3. konuk da doğrudur: sabun ve diş macunu bazik maddelerdir. 2. konuk ise çamaşır suyu (bazik) ile tuz ruhunu (asidik) aynı gruba koyarak yanılmıştır; ikisinin karıştırılması tehlikeli gazlar oluşturduğu için de bu yanılgı önemlidir.")
# 48
CIZ["P48"]=cubuklar(["Sitrik","Asetik","Laktik","Malik","Karbonik"],[9,6,4,3,2],"Ürün sayısı",renk="#a5d6a7",ylim=(0,11),gen=(5,2.8),xl="Etikette yazan asit")
q("veri_yorumlama","grafikli","kolay",
"Bir gıda denetçisi, markette rastgele seçtiği yiyecek ve içeceklerin etiketlerini okuyarak hangi asidin kaç üründe geçtiğini sayıyor ve grafiğe döküyor.\n\n**Denetçinin grafiğinde en çok üründe geçen asit, en çok hangi tür besinlerde bulunur?**",
["Turunçgillerde (limon, portakal)","Süt ürünlerinde (yoğurt, ayran)","Sirkede ve turşuda","Gazlı içeceklerde"],
[None,"Süt ürünlerinde laktik asit bulunur; grafikte 4 üründe geçmiştir.",
 "Sirke ve turşuda asetik asit bulunur; grafikte ikinci sıradadır.",
 "Gazlı içeceklerde karbonik asit bulunur; grafikte en az üründe geçmiştir."],
"Grafikte en uzun sütun sitrik aside aittir (9 ürün). Sitrik asit limon, portakal, mandalina gibi turunçgillerde bulunur ve birçok hazır besine ekşilik vermek için de eklenir. B ve C seçenekleri grafikteki diğer asitlere ait kaynaklardır; doğru cevap için önce en uzun sütun okunmalı, sonra bu asidin kaynağı bilinmelidir.","P48")
# 49
q("surec_siralama","öncüllü","zor",
"Ufuk Usta, eski bir evin bahçe duvarını boyamadan önce şu işleri yapıyor:\n\n1. Duvardaki pas ve kireç lekelerini seyreltik tuz ruhuyla siliyor.\n2. Duvarı bol suyla yıkayıp kurumaya bırakıyor.\n3. Kireç kaymağını suyla karıştırıp badana hazırlıyor.\n4. Hazırladığı badanayla duvarı boyuyor.\n\n**Ufuk Usta'nın 1. ve 3. adımlarda kullandığı maddeler hangi seçenekte doğru sınıflandırılmıştır?**",
["1. adım: asidik — 3. adım: bazik","1. adım: bazik — 3. adım: asidik","1. adım: asidik — 3. adım: asidik","1. adım: bazik — 3. adım: bazik"],
[None,"Tuz ruhu hidroklorik asittir; kireç kaymağı ise baziktir. Gruplar ters verilmiştir.",
 "Kireç kaymağı (sönmüş kireç) asidik değil baziktir.",
 "Tuz ruhu bazik değil asidiktir; pas ve kireci bu özelliğiyle çözer."],
"1. adımda kullanılan tuz ruhu hidroklorik asit çözeltisidir; asidik olduğu için pas ve kireç lekelerini çözer. 3. adımda kullanılan kireç kaymağı kalsiyum hidroksittir; baziktir ve badanada kullanılır. 2. adımda duvarın yıkanması, asit kalıntısının badanayla karışmaması içindir; diğer seçenekler iki maddeden en az birinin grubunu karıştırır.")
# 50
CIZ["P73"]=ciftcubuk(["K içeceği","L içeceği","M içeceği"],[6,6,0],[2,12,12],"Asit","Şeker","100 mL içecekteki miktar (g)",ylim=(0,16))
q("karsilastirma","grafikli","zor",
"Bir içecek firmasında eğitimli tadım ekibi üç içeceği değerlendiriyor: K \"çok ekşi\", L \"tatlı, hafif ekşi\", M \"yalnızca tatlı\" bulunuyor. İpek, içeceklerin içerik analizini grafikte inceliyor ve tat ile asitlik arasındaki ilişkiyi açıklamak istiyor.\n\n**İpek K ile L arasındaki tat farkını nasıl açıklamalıdır?**",
["İki içecekte asit miktarı eşittir; L'deki şeker ekşi tadı bastırmıştır.","L daha az ekşidir; öyleyse L'deki asit miktarı K'dekinden daha azdır.","L'deki şeker asidi yok etmiş, içeceği bazik hâle getirmiştir.","K'de şeker bulunmaz; bir içecek ancak şekersizse asidik olabilir."],
[None,"Tada bakıp grafiği kullanmamıştır; iki içecekte de 100 mL'de 6 g asit vardır.",
 "Şekeri baz sanmıştır; L'de asit hâlâ vardır ve ekşi tat az da olsa alınır.",
 "Şekeri asitliğe engel saymıştır; ayrıca K'de 2 g şeker vardır ve L de asidiktir."],
"K ve L'nin 100 mL'sinde 6'şar gram asit vardır; ikisi de asidiktir. L'de 12 g, K'de 2 g şeker bulunduğundan L'deki ekşi tat daha az algılanır. Asit içermeyen M ise yalnızca tatlıdır. Bu yüzden bir içeceğin tatlı olması asit içermediğini göstermez.","P73",kurgu="KG15",islev="Öğrenci içeceklerdeki asit ve şeker miktarı bilgisini yalnız görselden alır.")

# ===================== OYSS =====================
# O1
GEM["P51"]=("""Single panel: a tidy home kitchen and bathroom shown as two halves of the same picture divided by a thin vertical wall. Left half (kitchen): on the counter stand a lemon, a bottle of grape vinegar, a bowl of yogurt, a box of baking soda and a can of fizzy soda drink. Right half (bathroom): on the shelf stand a bar of soap, a tube of toothpaste, a bottle of bleach, a bottle of limescale remover with a corrosion hazard diamond icon (no letters) and a jar of drain-opener granules. Each item is clearly separated and numbered positions are left empty below each item for labels. No text, no numbers, no letters.""",["Mutfak: 1 limon · 2 sirke · 3 yoğurt · 4 kabartma tozu · 5 gazoz","Banyo: 6 sabun · 7 diş macunu · 8 çamaşır suyu · 9 kireç çözücü · 10 lavabo açıcı"])
o("siniflandirma","kolay",
"Ev ekonomisi dersinde Asya, evlerindeki mutfakta ve banyoda bulunan on ürünü numaralandırarak çiziyor ve bunları asit-baz gruplarına ayırmak istiyor.",
[("Çizimdeki ürünleri numaralarıyla asidik ve bazik olarak iki gruba ayırınız.","Asidik: 1 limon, 2 sirke, 3 yoğurt, 5 gazoz, 9 kireç çözücü. Bazik: 4 kabartma tozu, 6 sabun, 7 diş macunu, 8 çamaşır suyu, 10 lavabo açıcı.",3,
  "Sekiz ya da dokuz ürünü doğru gruplayan cevap 2 puan; beş-yedi ürünü doğru gruplayan cevap 1 puan. Kabartma tozunu ya da kireç çözücüyü yanlış gruba koyup gerisini doğru yapan cevap 2 puan alır."),
 ("Mutfaktaki asidik ürünlerden ikisinin içerdiği asidin adını yazınız.","Örneğin limon: sitrik asit; sirke: asetik asit; yoğurt: laktik asit; gazoz: karbonik asit (herhangi ikisi).",2,
  "Bir ürünün asidini doğru yazan cevap 1 puan; asit adlarını ürünler arasında karıştıran (ör. limon: laktik asit) cevaba o eşleşme için puan verilmez."),
 ("Asya'nın kardeşi \"Banyodaki ürünlerin hepsi baziktir.\" diyor. Bu görüşü çizimdeki bir ürünle değerlendiriniz.","Görüş yanlıştır; banyodaki kireç çözücü (9) asit içerir. Banyoda bazik ürünlerin yanında asidik ürünler de bulunur.",2,
  "\"Yanlıştır\" deyip örnek göstermeyen ya da örnek olarak bazik bir ürün veren cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=renk_tablo(["Sıvı","Mavi turnusol","Kırmızı turnusol"],[["1","renk:kırmızı","renk:kırmızı"],["2","renk:mavi","renk:mavi"],["3","renk:mavi","renk:kırmızı"],["4","renk:kırmızı","renk:kırmızı"]],ilk_gen=1.2,gen_h=1.9)
o("deney_yorumlama","orta",
"Bir fen öğretmeni dört şişeye limonata, tuzlu su, sabunlu su ve sirke koyuyor; şişeleri yalnızca 1-4 diye numaralandırıyor. Bora her sıvıyı mavi ve kırmızı turnusol kâğıdıyla deneyip kâğıtların son renklerini tabloya yazıyor.",
[("Tablodaki verilere göre her sıvının asidik, bazik ya da nötr olduğunu yazınız.","1: asidik, 2: bazik, 3: nötr, 4: asidik.",2,
  "Dört sıvıdan üçünü doğru sınıflandıran cevap 1 puan."),
 ("Şişelerde hangi sıvıların olabileceğini gerekçesiyle eşleştiriniz.","2 sabunlu sudur (tek bazik sıvı). 3 tuzlu sudur (tek nötr sıvı). 1 ve 4 limonata ve sirkedir; ikisi de asidik olduğu için turnusolle hangisinin hangisi olduğu ayırt edilemez.",3,
  "2 ve 3'ü doğru eşleştirip 1 ile 4'ün ayırt edilemeyeceğini belirtmeyen (ya da kesin bir eşleştirme yapan) cevap 2 puan; yalnız bir sıvıyı doğru eşleştiren cevap 1 puan."),
 ("1 ve 4 numaralı şişeleri birbirinden ayırt etmek için güvenli bir yol öneriniz.","Koku karşılaştırılabilir (sirkenin keskin kokusu vardır; şişe buruna yaklaştırılmadan elle hava yelpazelenerek koklanır) ya da renk ve bulanıklık karşılaştırılabilir (limonata bulanık-sarımsıdır). Tadına bakılmaz.",2,
  "Geçerli bir ayırt etme yolu önerip güvenlik kuralını (tatmamak ya da doğrudan koklamamak) belirtmeyen cevap 1 puan; tadına bakmayı öneren cevap 0 puan.")],"P52")
# O3
CIZ["P53"]=cubuklar(["Limon","Elma","Yoğurt","Domates","Sirke","Kola"],[5,4,3,3,5,2],"Öğrenci sayısı",renk="#ce93d8",ylim=(0,6.5),gen=(5.2,2.8),xl="En ekşi bulunan besin (oylama)")
o("veri_yorumlama","orta",
"Bir sınıfta 22 öğrenci, günlük hayatta en ekşi bulduğu besine oy veriyor ve sonuçlar grafikte gösteriliyor. (Oylama, öğrencilerin daha önceki deneyimlerine dayanmaktadır; sınıfta hiçbir şey tadılmamıştır.)",
[("Grafikteki besinlerden her birinin içerdiği asidi yazınız.","Limon: sitrik asit; elma: malik asit; yoğurt: laktik asit; domates: sitrik ve malik asit (sitrik asit kabul edilir); sirke: asetik asit; kola: karbonik asit (ve fosforik asit).",3,
  "Beş besinin asidini doğru yazan cevap 2 puan; üç ya da dört besinin asidini doğru yazan cevap 1 puan."),
 ("Grafiğe bakarak \"Asitlerin hepsi aynı ekşiliktedir.\" yargısını değerlendiriniz.","Yargı desteklenmez; öğrencilerin oyları besinler arasında farklı dağılmıştır, besinler farklı ekşilikte algılanmıştır. Ekşiliği farklı asitler ve farklı miktarlar belirler.",2,
  "Yargının yanlış olduğunu söyleyip grafikteki oy farkını gerekçe olarak kullanmayan cevap 1 puan."),
 ("Bu oylamanın asitlik derecesini ölçmek için neden güvenilir bir yöntem olmadığını yazınız.","Oylar kişisel algıya dayanır; tat duyusu kişiden kişiye değişir ve bazı maddelerde şeker gibi başka tatlar ekşiliği gizler. Asitlik, tat yerine ayraç gibi bilimsel bir yöntemle belirlenmelidir.",2,
  "Kişisel algıya dayandığını belirtip bilimsel bir ölçme yolu önermeyen cevap 1 puan.")],"P53")
# O4
GEM["P54"]=("""Two panels side by side. Panel 1 (left): a person in a kitchen holding their upper stomach with a pained face, a plate of fried fatty food on the table. Panel 2 (right): the same person drinking water after chewing a white tablet, a small open box of chewable stomach tablets on the table, now looking relieved. Simple cut-away stomach drawing as a small circular inset in each panel: in panel 1 the stomach contents drawn in reddish tone with small bubbles rising toward the oesophagus; in panel 2 the stomach contents drawn in a calmer pale tone without bubbles. No text, no numbers, no arrows.""",["1","2"])
o("neden_sonuc","orta",
"Çağan'ın amcası yağlı bir yemekten sonra midesinde yanma hissediyor; bir mide ilacı içtikten sonra rahatlıyor. Çizimde bu iki an gösterilmiştir.",
[("1. çizimde amcanın hissettiği yanmanın nedenini mide özsuyunun içeriğiyle açıklayınız.","Mide özsuyunda hidroklorik asit bulunur; asit fazlalaşınca ya da yemek borusuna kaçınca yanma hissedilir.",2,
  "Yanmayı yalnız \"midedeki asit\" diye açıklayıp asidin adını (hidroklorik asit) ya da fazlalaşmasını belirtmeyen cevap 1 puan."),
 ("Amcanın içtiği ilacın asit mi baz mı olduğunu yazınız ve rahatlamayı açıklayınız.","İlaç bazdır (ör. magnezyum hidroksit). Baz, midedeki asidin bir kısmıyla tepkimeye girerek asidin etkisini azaltır, yanma hafifler.",2,
  "\"Baz\" deyip rahatlamayı asidin etkisinin azalmasıyla açıklamayan cevap 1 puan."),
 ("Mide ilacının sık ve gereğinden fazla kullanılmasının neden doğru olmadığını mide asidinin görevlerinden biriyle açıklayınız.","Mide asidi mikropları öldürür ve proteinlerin sindirimine yardım eder; ilaç gereğinden fazla kullanılırsa bu görevler aksayabilir.",2,
  "Mide asidinin görevlerinden birini yazıp ilacın fazla kullanımıyla ilişkilendirmeyen cevap 1 puan.")],"P54")
# O5 — deney tasarlatan
o("deney_tasarimi","zor",
"Damla, evdeki bazı sıvıların asidik mi bazik mi olduğunu bulmak istiyor. Elinde mavi ve kırmızı turnusol kâğıtları, beş temiz bardak, bir damlalık ve şu sıvılar var: portakal suyu, sirke, sabunlu su, çamaşır sodası çözeltisi ve musluk suyu.",
[("Bu deney için bir araştırma sorusu yazınız.","Evdeki sıvılardan hangileri asidik, hangileri baziktir? (ya da: Bu sıvılar turnusol kâğıtlarının rengini nasıl değiştirir?)",1,
  "Kısmi puan yoktur."),
 ("Deneyin adımlarını güvenlik önlemleriyle birlikte sırasıyla yazınız.","1) Eldiven ve gözlük takılır. 2) Her sıvı ayrı, etiketli bir bardağa konur. 3) Her sıvıdan damlalıkla (her seferinde yıkanarak) bir mavi ve bir kırmızı turnusol kâğıdına damlatılır. 4) Kâğıtların renkleri tabloya yazılır. 5) Sıvıların hiçbiri tadılmaz, karıştırılmaz.",3,
  "Turnusol kâğıtlarının iki renginin de kullanıldığı ve sonuçların kaydedildiği adımları yazıp güvenlik önlemi belirtmeyen cevap 2 puan; yalnız \"sıvıları kâğıda damlatırım\" düzeyinde kalan cevap 1 puan."),
 ("Beklediğiniz sonuçları bir tablo hâlinde gösteriniz.","Portakal suyu ve sirke: mavi turnusol kırmızı olur (asidik). Sabunlu su ve çamaşır sodası: kırmızı turnusol mavi olur (bazik). Musluk suyu: iki kâğıt da rengini korur (yaklaşık nötr).",3,
  "Beş sıvıdan dördünün beklenen sonucunu doğru yazan cevap 2 puan; iki ya da üç sıvının sonucunu doğru yazan cevap 1 puan; tablo biçimi kullanılmasa da içerik doğruysa puan verilir.")])
# O6
CIZ["P56"]=tablo(["Ürün","Etiketteki içerik"],[["Kireç sökücü","hidroklorik asit"],["Yağ çözücü","potasyum hidroksit"],["Çamaşır suyu","sodyum hipoklorit, sodyum hidroksit"],["Limon tuzu","sitrik asit"],["Lavabo açıcı","sodyum hidroksit"]],gen=(5.4,2.4))
o("karar_tasarim","zor",
"Bir temizlik şirketinde çalışan Nil Hanım, yeni personele hangi işte hangi ürünün kullanılacağını öğretmek için ürünlerin etiketlerindeki içerik bilgilerini tabloda topluyor.",
[("Tablodaki ürünleri asidik ve bazik olarak gruplayınız.","Asidik: kireç sökücü, limon tuzu. Bazik: yağ çözücü, çamaşır suyu, lavabo açıcı.",2,
  "Dört ürünü doğru gruplayan cevap 1 puan."),
 ("Fırın kapağındaki yanık yağ lekesi ve duşakabindeki kireç izi için hangi ürünleri önerirsiniz? Gerekçesiyle yazınız.","Yağ lekesi için yağ çözücü: bazlar yağı çözer. Kireç izi için kireç sökücü ya da limon tuzu: asitler kireçle tepkimeye girip onu çözer.",3,
  "İki işi de doğru ürünle eşleştirip yalnız birinin gerekçesini yazan cevap 2 puan; yalnız bir işi doğru ürünle eşleştiren cevap 1 puan."),
 ("Personelden biri \"İki ürünü karıştırırsam daha güçlü temizler.\" diyor. Bu davranışın neden tehlikeli olduğunu tablodan bir örnekle açıklayınız.","Asidik bir ürün (ör. kireç sökücü) ile çamaşır suyu karıştırılırsa zehirli gaz (klor) açığa çıkabilir; asit ile baz birbirinin etkisini de azaltır. Ürünler asla karıştırılmamalıdır.",2,
  "Tehlikeyi belirtip tablodan bir örnek çift vermeyen cevap 1 puan.")],"P56")
# O7
o("gunluk_yasam","kolay",
"Hazal, büyükannesinin limonlu kek tarifini uyguluyor. Yoğurt ile limon suyunu çırpıp kabartma tozu eklediği anda karışım köpürüyor. Büyükannesi, kekin gözenekli olmasının bu sırada çıkan gazdan kaynaklandığını söylüyor.",
[("Yoğurt, limon suyu ve kabartma tozunun asit-baz grubunu yazınız.","Yoğurt ve limon suyu asidik, kabartma tozu baziktir.",2,
  "Üç malzemeden ikisini doğru gruplayan cevap 1 puan."),
 ("Yoğurt ile limon suyunda bulunan asitlerin adlarını yazınız.","Yoğurtta laktik asit, limon suyunda sitrik asit bulunur.",2,
  "Asitlerden yalnız birini doğru adlandıran ya da ikisini yer değiştiren cevap 1 puan."),
 ("Evde kabartma tozu kalmasaydı onun yerine sirke eklemenin keki neden kabartmayacağını açıklayınız.","Sirke de yoğurt ve limon gibi asidiktir; karışımda tepkimeye gireceği bazik bir madde bulunmaz, bu yüzden gaz çıkışı olmaz ve kek kabarmaz.",3,
  "Sirkenin asidik olduğunu yazıp ortamda baz kalmadığını belirtmeyen cevap 2 puan; yalnız \"gaz çıkmaz\" diyen cevap 1 puan.")])
# O8
CIZ["P58"]=ciftcubuk(["Ev 1","Ev 2","Ev 3","Ev 4"],[8,6,9,5],[5,7,6,4],"Asidik ürün","Bazik ürün","Ürün sayısı",ylim=(0,11),gen=(5,2.8))
o("veri_yorumlama","orta",
"Bir proje ödevinde Leyla ve arkadaşları dört farklı evde bulunan asidik ve bazik ürünleri sayıyor ve sonuçları grafikte gösteriyor.",
[("Hangi evde bazik ürün sayısı asidik ürün sayısından fazladır? Grafikten değerleri yazarak gösteriniz.","Ev 2; asidik ürün 6, bazik ürün 7'dir.",2,
  "Ev 2'yi bulup değerleri yazmayan cevap 1 puan."),
 ("Dört evdeki toplam asidik ve bazik ürün sayılarını karşılaştırınız.","Toplam asidik ürün 8 + 6 + 9 + 5 = 28; toplam bazik ürün 5 + 7 + 6 + 4 = 22. Asidik ürünler 6 tane fazladır.",2,
  "Toplamlardan yalnız birini doğru hesaplayan ya da karşılaştırmayı hesap göstermeden yapan cevap 1 puan."),
 ("Evlerde asidik ürünlerin genellikle daha çok olmasını, ürünlerin kullanıldığı yerlere göre açıklayınız.","Asidik ürünlerin çoğu mutfakta kullanılan besinlerdir (limon, sirke, yoğurt, turşu, meyveler, gazlı içecekler); besin çeşidi çok olduğu için sayıları fazladır. Bazik ürünler daha çok temizlik ve bakım ürünleridir.",2,
  "Asidik ürünlerin besinlerde yaygın olduğunu söyleyip örnek vermeyen cevap 1 puan.")],"P58")
# O9
GEM["P59"]=("""Single panel: a school science fair stand. On a table covered with a cloth are three groups of everyday objects arranged in three trays (left, middle, right) with empty space for labels in front of each tray. Left tray: a lemon, a green apple, a small bottle of vinegar, a cup of yogurt. Middle tray: a glass of plain water, a bowl of table salt, a cup of sugar. Right tray: a bar of soap, a tube of toothpaste, a box of baking soda, a small bottle of glass cleaner. A student stands behind the table holding a strip of blue and a strip of red test paper. No text, no numbers, no letters.""",["1. tepsi","2. tepsi","3. tepsi"])
o("siniflandirma","orta",
"Bilim fuarında Miray, günlük hayattan maddeleri üç tepsiye ayırmış; ziyaretçilerden tepsilerin hangi ölçüte göre ayrıldığını bulmalarını istiyor.",
[("Miray'ın tepsileri hangi ölçüte göre ayırdığını yazınız. Her tepsinin grubunu belirtiniz.","Maddelerin asitlik-bazlık durumuna göre: 1. tepsi asidik, 2. tepsi nötr, 3. tepsi bazik maddeler.",2,
  "Ölçütü doğru yazıp tepsilerden yalnız ikisinin grubunu doğru veren cevap 1 puan."),
 ("Bir ziyaretçi elindeki gazozu hangi tepsiye koymalıdır? Gerekçesiyle yazınız.","1. tepsiye; gazoz karbonik asit içerdiği için asidiktir.",2,
  "Tepsiyi doğru seçip gerekçe yazmayan cevap 1 puan."),
 ("Miray'ın elindeki turnusol kâğıtlarıyla 2. tepsideki maddelerin nötr olduğunu nasıl gösterebileceğini yazınız.","Maddeler suda çözülüp mavi ve kırmızı turnusol kâğıtlarına damlatılır; iki kâğıdın da rengi değişmezse madde nötrdür.",3,
  "İki kâğıdın da kullanılması gerektiğini belirtmeden yalnız bir kâğıtla test öneren cevap 2 puan; \"turnusolle denerim\" deyip beklenen sonucu yazmayan cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=sema(["Hamura\nkabartma\ntozu katılır","Fırında\nısınır","Gaz\nkabarcıkları\noluşur","Kek\nkabarır"],gen=(6,1.45),w=1.75,h=1.0,renk="#fce4ec",kenar="#ad1457")
o("surec_siralama","orta",
"Pastacılık bölümünde okuyan Güneş, kek yapımında kabartma tozunun görevini akış şemasıyla anlatıyor.",
[("Kabartma tozunun asit-baz grubunu ve içerdiği maddeyi yazınız.","Baziktir; sodyum bikarbonat içerir.",2,
  "Grubu ya da içerdiği maddeyi tek başına doğru yazan cevap 1 puan."),
 ("Şemanın 3. kutusundaki olayın keki nasıl kabarttığını açıklayınız.","Kabartma tozu ısınınca karbon dioksit gazı oluşturur; gaz kabarcıkları hamurun içinde hapsolur ve hamuru şişirir.",2,
  "Gaz oluştuğunu söyleyip hamurun içinde tutulmasını ya da şişirmeyi açıklamayan cevap 1 puan."),
 ("Kabartma tozu yerine şeker konulursa şemanın hangi aşamaları değişir? Nedenini yazınız.","3. ve 4. kutular değişir: şeker gaz oluşturmaz, kabarcık oluşmaz ve kek kabarmaz. Şeker nötr bir maddedir ve kabartma tozunun görevini yapamaz.",3,
  "Değişen aşamaları doğru belirtip nedeni yazmayan cevap 2 puan; yalnız \"kek kabarmaz\" diyen cevap 1 puan.")],"P60")
# O11
o("gunluk_yasam","zor",
"Bir kütüphanenin restorasyon atölyesinde yüz yıllık kitapların sayfaları sararmış ve kırılganlaşmıştır. Uzman Kayra, üretim sırasında kâğıtta kalan asidin sayfaları yıllar içinde yıprattığını söylüyor. Sağlam sayfalara, içinde ince toz hâlinde bir madde bulunan sıvı püskürtülerek yıpranma yavaşlatılıyor.",
[("Püskürtülen maddenin asit-baz grubunu nedeniyle yazınız.","Baziktir; bazik madde kâğıtta kalan asitle tepkimeye girerek onun yıpratıcı etkisini azaltır.",2,
  "\"Bazik\" yazıp asidin etkisinin azaltılmasından söz etmeyen cevap 1 puan."),
 ("Sayfalara zarar vermeden kâğıdın asidik olduğunu gösterecek bir denemeyi beklenen sonucuyla yazınız.","Kitaptan kendiliğinden kopmuş küçük bir kâğıt parçası az miktarda saf suda bekletilir, suya mavi turnusol kâğıdı batırılır; kâğıt kırmızıya dönerse su asidiktir, asit kâğıttan suya geçmiştir.",3,
  "Turnusol denemesini sonucuyla yazıp kopmuş parça ya da saf su kullanma gibi koruyucu bir önlem belirtmeyen cevap 2 puan; yalnız \"turnusolle bakılır\" diyen cevap 1 puan."),
 ("Bir gönüllünün \"Sararan yerleri limon suyuyla ağartalım.\" önerisini değerlendiriniz.","Uygun değildir; limon suyu sitrik asit içerir, kâğıttaki asit miktarını artırıp yıpranmayı hızlandırır.",2,
  "Uygun olmadığını yazıp limon suyunun asidik olduğunu gerekçe göstermeyen cevap 1 puan.")])
# O12 — deney tasarlatan
o("hipotez_sinama","zor",
"Kuzey, \"Ekşi tadı olan her besin asit içerir; ekşi tadı olmayan besinler ise asit içermez.\" hipotezini sınamak istiyor. Laboratuvarda tadım yapılamayacağını bildiğinden besinlerin tadını önceki deneyimlerine göre yazacak ve turnusol kâğıdı kullanacak.",
[("Hipotezi sınamak için seçeceğiniz besinleri iki gruba ayırarak yazınız (her gruptan en az üç besin).","Ekşi tatlı: limon, elma, yoğurt, sirke. Ekşi tatlı olmayan: süt, salatalık, şekerli su, ekmek suyu (herhangi üçer tane).",2,
  "Gruplardan yalnız birini en az üç uygun besinle yazan cevap 1 puan."),
 ("Deneyde kontrol edilmesi gereken iki değişkeni ve ölçeceğiniz değişkeni yazınız.","Kontrol: her besinden eşit miktarda sıvı ya da çözelti, aynı tür ve boyutta turnusol kâğıdı, aynı bekleme süresi. Ölçülen: mavi turnusol kâğıdının renk değişimi.",3,
  "İki kontrol değişkenini yazıp ölçülen değişkeni yazmayan cevap 2 puan; yalnız bir kontrol değişkeni ya da yalnız ölçülen değişkeni yazan cevap 1 puan."),
 ("Süt de mavi turnusol kâğıdını çok az kırmızılaştırırsa hipotez hakkında ne söylersiniz?","Hipotezin ikinci kısmı çürütülür: ekşi tadı belirgin olmayan bir besin de asit içerebilir. Tat, asitliği belirlemek için yeterli bir ölçüt değildir.",2,
  "Hipotezin çürütüldüğünü söyleyip tadın yetersiz bir ölçüt olduğunu açıklamayan cevap 1 puan.")])
# O13
CIZ["P63"]=agac(["Sirke asetik asit içerir.","Çamaşır suyu asidik bir temizlik ürünüdür.","Kabartma tozu baziktir."])
o("tanilayici_agac","orta",
"Okulun fen haftasında öğrenciler, panodaki tanılayıcı dallanmış ağaçta üç ifadeyi I'den başlayarak doğru (D) ya da yanlış (Y) diye değerlendirip bir çıkışa ulaşıyor.",
[("Öğrencinin bütün ifadeleri doğru değerlendirdiğinde ulaşacağı çıkışı yazınız ve yolu gösteriniz.","I: D, II: Y, III: D; 3. çıkış.",2,
  "Üç ifadenin D-Y değerlendirmesini doğru yapıp çıkışı yanlış okuyan cevap 1 puan."),
 ("Öğrenci 4. çıkışa ulaşmıştır. Hangi ifadeyi yanlış değerlendirmiştir? Doğrusunu açıklayınız.","III'ü yanlış değerlendirmiştir; kabartma tozu sodyum bikarbonat içerdiği için baziktir, ifade doğrudur.",2,
  "Hatalı ifadeyi bulup açıklama yazmayan cevap 1 puan."),
 ("II numaralı ifadeyi doğru bir ifadeye dönüştürünüz.","Çamaşır suyu bazik bir temizlik ürünüdür.",1,
  "Kısmi puan yoktur.")],"P63")
# O14
CIZ["P64"]=kartlar([("Ece","\"Sabunun kayganlığı\nasidik olmasından\nkaynaklanır.\""),("Kaan","\"Gazlı içecekler\nkarbonik asit\niçerir.\""),("Lina","\"Diş macunu ağızdaki\nasitlerin etkisini\nazaltır.\"")],sutun=3,gen=(6,1.8),h=1.25,renk="#e0f7fa",kenar="#00838f")
o("gorus_degerlendirme","orta",
"Fen dersinde üç öğrenci asit ve bazların günlük hayattaki örnekleriyle ilgili görüşlerini konuşma kartlarına yazıyor.",
[("Hangi öğrencilerin görüşleri doğrudur? Her biri için kısa bir gerekçe yazınız.","Kaan doğrudur: gazlı içeceklere eklenen karbon dioksit karbonik asit oluşturur. Lina doğrudur: diş macunu hafif baziktir ve asitlerin etkisini azaltır.",2,
  "İki öğrenciyi doğru belirleyip gerekçe yazmayan ya da yalnız birini gerekçesiyle veren cevap 1 puan."),
 ("Yanlış görüşü düzeltiniz.","Ece'nin görüşü yanlıştır; sabun bazik bir maddedir ve kayganlığı bazik özelliğinden kaynaklanır.",2,
  "Ece'yi bulup düzeltmeyi yapmayan cevap 1 puan."),
 ("Lina'nın görüşünü destekleyen bir günlük yaşam önerisi yazınız.","Şekerli yiyeceklerden sonra dişleri diş macunuyla fırçalamak; böylece bakterilerin ürettiği asitlerin mineye etkisi azalır.",2,
  "Fırçalamayı önerip asitlerle ilişkisini açıklamayan cevap 1 puan.")],"P64")
# O15
GEM["P65"]=("""Single panel: a car mechanic's workshop. On a workbench stand: a car battery with a corrosion hazard diamond icon (no letters) on its side, a bottle of drain cleaner with the same icon, a can of motor oil, and a bucket of soapy water with a sponge. A mechanic in overalls is putting on thick rubber gloves and safety goggles, standing in front of the bench. No text, no numbers, no letters.""",[])
o("karar_tasarim","zor",
"Oto tamircisi Yiğit Usta, dükkânındaki ürünler için bir güvenlik panosu hazırlıyor. Tezgâhında akü, lavabo açıcı, motor yağı ve sabunlu su var.",
[("Tezgâhtaki ürünlerden asit ve baz içerenleri, içerdikleri maddenin adıyla yazınız.","Akü: sülfürik asit (asidik). Lavabo açıcı: sodyum hidroksit (bazik). Sabunlu su: bazik (sabun).",3,
  "Üç ürünün ikisini maddesi ya da grubuyla doğru veren cevap 2 puan; yalnız birini doğru veren cevap 1 puan."),
 ("Ustanın aküyle ve lavabo açıcıyla çalışırken giydiği eldiven ve gözlüğün nedenini açıklayınız.","Sülfürik asit ve sodyum hidroksit kuvvetli maddelerdir; cildi yakar, göze zarar verir, kumaşı aşındırır. Eldiven ve gözlük bu temasları önler.",2,
  "Tehlikeyi yalnız bir ürün için açıklayan cevap 1 puan."),
 ("Ürünlerin üzerindeki eşkenar dörtgen şeklindeki işaret neyi anlatır? Panoya bu işaret için bir uyarı cümlesi yazınız.","Aşındırıcı (yakıcı) madde işaretidir. Örnek uyarı: \"Bu ürün cildi ve gözleri yakar; eldiven ve gözlük olmadan dokunmayınız.\"",2,
  "İşaretin anlamını doğru yazıp uyarı cümlesi yazmayan cevap 1 puan.")],"P65")

_harf_duzelt()
