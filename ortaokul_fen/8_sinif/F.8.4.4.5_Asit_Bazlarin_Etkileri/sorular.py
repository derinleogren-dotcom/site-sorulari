KOD="F.8.4.4.5"; AD="Asit ve bazların çeşitli maddeler üzerindeki etkilerini gözlemler."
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
CIZ["P70"]=beherler([dict(sivi="renksiz",cisim="şerit",cisim_renk="#8d8d8d",kab=14,et="1\nKaplamasız"),dict(sivi="renksiz",cisim="şerit",cisim_renk="#ffe082",kab=0,et="2\nVazelin sürülmüş"),dict(sivi="renksiz",cisim="şerit",cisim_renk="#64b5f6",kab=0,et="3\nPlastik kaplı")],gen=(5.4,3.0))
q("deney_yorumlama","görselli","kolay",
"Bisiklet tamircisi Arif, özdeş üç demir çubuktan birini olduğu gibi bırakıyor, ikisinin yüzeyini kaplıyor. Çubukları aynı asit çözeltisinden eşit miktarda bulunan kaplara koyup bir süre bekliyor.\n\n**Arif'in gözlemini en iyi açıklayan ifade hangisidir?**",
["Kaplama, asidin demire değmesini önlemiş; tepkime yalnız 1. kapta olmuştur.",
 "Demir asitle tepkimeye girmez; kabarcıklar 1. kaptaki havadan oluşmuştur.",
 "Kaplama, çözeltiyi nötr hâle getirmiş; 2. ve 3. kaplarda asit kalmamıştır.",
 "Asit, kaplama maddeleriyle demirden daha hızlı tepkimeye girmiştir."],
[None,"Kabarcıkları tepkimeye değil havaya bağlar; aynı sıvıdaki öteki iki kapta kabarcık yoktur.",
 "Kabarcık çıkmamasını asidin bitmesi sayar; vazelin ve plastik asitle tepkimeye girmez.",
 "Tepkimenin olduğu kabı karıştırır; kaplanmış çubukların çevresinde kabarcık yoktur."],
"Üç kapta asit çözeltisi ve demir aynıdır; değişen yalnız çubuğun yüzeyidir. Kabarcıklar yalnız kaplamasız çubuğun çevresinde oluşmuştur; asit demirle tepkimeye girmiş ve gaz çıkmıştır. Vazelin ve plastik, asidin demire değmesini engellediği için öteki kaplarda tepkime görülmez.","P70",kurgu="KG3",islev="Öğrenci hangi kapta kabarcık oluştuğunu yalnız görselden alır.")
# 2
GEM["P02"]=("""Three panels side by side showing the same fresh white chicken egg in a clear glass jar filled with clear vinegar. Panel 1 (start): the egg sits at the bottom with its normal hard white shell; many small gas bubbles cover the shell surface. Panel 2 (after one day): the shell looks thinner and patchy, a foamy layer of bubbles on the liquid surface. Panel 3 (after two days): the egg has no hard shell left; it looks translucent, slightly larger and rubbery, with the yolk faintly visible inside, held only by a thin membrane. No text, no numbers, no arrows.""",["Başlangıç","1 gün sonra","2 gün sonra"])
q("neden_sonuc","görselli","kolay",
"Sevim, bir yumurtayı sirke dolu kavanoza bırakıyor ve iki gün boyunca gözlem yapıyor.\n\n**Sevim'in gözlemlerinin açıklaması aşağıdakilerden hangisidir?**",
["Sirkedeki asit, yumurta kabuğuyla tepkimeye girerek kabuğu çözmüştür.","Sirke bazik olduğu için yumurta kabuğunu çözmüştür.","Yumurta sirkeyi emdiği için kabuğu yumuşamıştır.","Sirkedeki su kabuğu eritmiştir."],
[None,"Sirke asetik asit içerir; bazik değildir.",
 "Kabuk emilimle yumuşamamış, tepkimeyle çözülmüştür; kabarcıklar tepkimenin göstergesidir.",
 "Yumurta kabuğu suda çözünmez; aynı yumurta suda günlerce bozulmadan kalır."],
"Birinci çizimde kabuğun yüzeyinde gaz kabarcıkları, son çizimde ise kabuğun tamamen kaybolduğu görülür. Yumurta kabuğu kalsiyum karbonat içerir; sirkedeki asetik asit bu maddeyle tepkimeye girer, karbon dioksit gazı açığa çıkar ve kabuk çözülür. Kabarcıkların oluşması bir kimyasal tepkimenin gerçekleştiğini gösterir; C seçeneği bunu basit bir emilim sanır.","P02",kurgu='KG17',islev='Öğrenci kabuğun günlere göre değişimini yalnız görselden alır.')
# 3
CIZ["P03"]=tablo(["Metal","Asit çözeltisi","Baz çözeltisi"],[["Magnezyum","tepkime var","tepkime yok"],["Çinko","tepkime var","tepkime var"],["Alüminyum","tepkime var","tepkime var"],["Bakır","tepkime yok","tepkime yok"]],gen=(4.8,2.2))
q("veri_yorumlama","tablolu","kolay",
"Bir kimya öğretmeni, dört metalin asit ve baz çözeltileriyle verdiği tepkimeleri tabloda özetliyor.\n\n**Öğretmenin tablosuna göre aşağıdakilerden hangisi doğrudur?**",
["Çinko ve alüminyum hem asitle hem bazla tepkimeye girer.","Asitler bütün metallerle tepkimeye girer.","Bazlar hiçbir metalle tepkimeye girmez.","Magnezyum yalnız bazla tepkimeye girer."],
[None,"Bakır asitle tepkimeye girmemiştir; genelleme yanlıştır.",
 "Çinko ve alüminyum bazla da tepkimeye girmiştir.",
 "Magnezyum asitle tepkimeye girmiş, bazla girmemiştir; ilişki ters kurulmuştur."],
"Tabloda çinko ve alüminyum hem asit hem baz çözeltisiyle tepkimeye girmiştir. Magnezyum yalnız asitle, bakır ise ikisiyle de tepkimeye girmemiştir. Bu tablo, asitlerin birçok metali aşındırdığını ama hepsini aşındırmadığını, bazların da bazı metallerle tepkimeye girebildiğini gösterir.","P03",kurgu='KG8',islev='Öğrenci metallerin iki çözeltideki sonucunu yalnız görselden alır.')
# 4
GEM["P04"]=("""Two panels side by side. Panel 1 (left): an old marble statue of a seated figure in a city square, its surface rough and eroded, facial details worn away, dark streaks running down from the head. Panel 2 (right): a close-up of the same kind of marble block on a laboratory bench with a few drops of clear lemon juice on it; small foaming bubbles appear where the drops touch the stone. No text, no numbers, no arrows.""",["1","2"])
q("neden_sonuc","görselli","orta",
"Müze görevlisi Bülent Bey, şehir meydanındaki mermer heykelin yıllar içinde aşındığını gösteriyor; ardından laboratuvarda mermer parçasına limon suyu damlatıyor.\n\n**Görevlinin iki çizimi bir arada göstermesinin amacı aşağıdakilerden hangisidir?**",
["Mermerin asidik maddelerle tepkimeye girerek aşındığını göstermek","Mermerin bazik maddelerle tepkimeye girerek aşındığını göstermek","Limon suyunun mermeri parlattığını göstermek","Mermerin suda çözündüğünü göstermek"],
[None,"Limon suyu bazik değil asidiktir; köpüren tepkime asidin etkisidir.",
 "Damlanın değdiği yerde kabarcık oluşmuştur; bu parlatma değil, tepkimedir.",
 "Mermer suda belirgin biçimde çözünmez; aşınma asitle olan tepkimeden kaynaklanır."],
"İkinci çizimde limon suyunun değdiği yerde mermer köpürmekte, yani gaz çıkararak tepkimeye girmektedir. Mermer kalsiyum karbonat içerir ve asitlerle tepkimeye girerek aşınır; açık havadaki heykeller de yağmurla gelen asidik maddeler nedeniyle yıllar içinde aşınır. Görevli bu iki gözlemi birleştirerek heykeldeki aşınmanın nedenini anlatmaktadır.","P04")
# 5
q("karar_tasarim","uzun şıklı","kolay",
"Otel çamaşırhanesinde çalışan Gülten Hanım'ın iki işi vardır: havlulardaki yağ lekesini çıkarmak ve kazanın içinde biriken kireci temizlemek. Elinde biri asidik, öteki bazik iki temizleyici bulunuyor.\n\n**Gülten Hanım'ın işlere uygun seçimi ve gerekçesi hangisidir?**",
["Yağ için bazik, kireç için asidik; bazlar yağı, asitler kireci çözer.",
 "Yağ için asidik, kireç için bazik; asitler yağı, bazlar kireci çözer.",
 "İki iş için de asidik; asitler hem yağı hem kireci çözer.",
 "İki iş için de bazik; bazlar hem yağı hem kireci çözer."],
[None,"Asit ve bazın etkilerini yer değiştirerek eşleştirir; yağı çözen bazlardır.",
 "Asitlerin her lekeyi çözdüğünü sanır; asitler yağı çözmez.",
 "Bazların her lekeyi çözdüğünü sanır; bazlar kirece (kalsiyum karbonat) etki etmez."],
"Bazlar yağları çözer; bu yüzden sabun ve yağ çözücüler baziktir. Kireç, kalsiyum karbonattır ve asitlerle tepkimeye girerek çözülür; kireç sökücüler bu yüzden asidiktir. Yağ lekesi için bazik, kazan kireci için asidik temizleyici seçilir ve iki ürün birbirine karıştırılmaz.",kurgu="KG8")
# 6
GEM["P06"]=("""Single panel: a bathroom sink seen in side cut-away. The drain pipe below shows a thick clump of hair and grease; a gloved hand pours clear liquid from a plastic drain-cleaner bottle (corrosion hazard diamond icon, no letters) into the drain. In a small circular inset: the hair clump partly dissolved, with only thin strands left, and water flowing through the pipe. No text, no numbers, no arrows.""",[])
q("neden_sonuc","görselli","kolay",
"Elinde eldivenle lavabo açıcıyı gidere döken Cengiz, bir süre sonra borunun açıldığını görüyor.\n\n**Lavabo açıcının boruyu açabilmesi bazların hangi etkisiyle açıklanır?**",
["Bazların saç ve yağ gibi maddeleri çözmesiyle","Bazların metalleri aşındırmasıyla","Bazların mermeri aşındırmasıyla","Bazların suyu buharlaştırmasıyla"],
[None,"Tıkanıklık metalden değil saç ve yağdan oluşmuştur; boruyu aşındırmak istenen bir etki değildir.",
 "Mermeri aşındırmak asitlerin etkisidir; ayrıca tıkanıklıkta mermer yoktur.",
 "Lavabo açıcının etkisi buharlaştırma değil, tıkanıklığı oluşturan maddeleri çözmedir."],
"Kesitte borunun saç ve yağ birikintisiyle tıkandığı, iç çizimde ise birikintinin büyük ölçüde çözüldüğü görülür. Lavabo açıcılar sodyum hidroksit gibi kuvvetli bazlar içerir; bazlar yağları ve saç gibi protein yapılı maddeleri çözer. Cengiz'in eldiven kullanması da bazların cilde aynı etkiyi yapabileceğini gösterir.","P06")
# 7
CIZ["P07"]=cizgiler([0,6,12,18,24,30],[[6.0,4.6,3.3,2.0,0.9,0.3]],[""],"Süre (saat)","Kabuğun kütlesi (g)",ylim=(0,7),gen=(5,2.9))
q("veri_yorumlama","grafikli","orta",
"Ev ödevi için Nazan, sirkeye bıraktığı yumurtanın kabuğunu belirli aralıklarla çıkarıp tartıyor ve kütle değişimini grafikle gösteriyor (temsilî veriler).\n\n**Nazan'ın grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
["18. saatte kabuğun kütlesi başlangıçtakinin üçte birine inmiştir.","Kabuğun kütlesi zamanla artmıştır.","30. saatte kabuk tamamen çözünmüştür.","Kabuğun kütlesi 12. saatten sonra değişmemiştir."],
[None,"Grafik azalan bir eğilim gösterir; kütle artmamıştır.",
 "30. saatte 0,3 g kabuk kalmıştır; tamamen çözünmemiştir.",
 "Kütle 12. saatten sonra da 3,3 g'dan 0,3 g'a azalmıştır."],
"Grafikte kabuğun kütlesi başlangıçta 6,0 g, 18. saatte 2,0 g'dır; 2 g, 6 g'ın üçte biridir. Kütlenin sürekli azalması sirkedeki asidin kabukla tepkimeye girip onu çözdüğünü gösterir. 30. saatte grafik 0,3 g'ı gösterdiği için kabuğun tamamen çözündüğünü söylemek veriyle çelişir.","P07")
# 8
q("gorus_degerlendirme","bağlam","orta",
"Asit ve bazların maddelere etkisi tartışılırken üç öğrenci şunları söylüyor:\nGönül: \"Asitler bütün metalleri aşındırır; altın bile asitten etkilenir.\"\nHarun: \"Asitler mermer ve yumurta kabuğu gibi maddelerle tepkimeye girerek gaz çıkarır.\"\nİlknur: \"Bazlar yağları çözdüğü için temizlik ürünlerinde kullanılır.\"\n\n**Hangi öğrencilerin söyledikleri doğrudur?**",
["Harun ve İlknur","Yalnız Gönül","Gönül ve Harun","Gönül ve İlknur"],
[None,"Gönül yanılmaktadır; altın, bakır gibi metaller asitlerle tepkimeye girmez.",
 "Harun doğrudur ama Gönül'ün görüşü yanlıştır.",
 "İlknur doğrudur ama Gönül'ün görüşü yanlıştır."],
"Harun doğrudur: mermer ve yumurta kabuğu kalsiyum karbonat içerir; asitle tepkimeye girerek karbon dioksit gazı çıkarır. İlknur da doğrudur: bazlar yağları çözer ve bu özellik sabun, deterjan gibi ürünlerde kullanılır. Gönül'ün görüşü yanlıştır; asitler birçok metali aşındırsa da altın, gümüş ve bakır gibi metaller seyreltik asitlerden etkilenmez.")
# 9
CIZ["P09"]=cubuklar(["Limon\nsuyu","Sirke","Saf su","Sabunlu\nsu"],[1.8,1.2,0,0],"Kütle kaybı (g)",renk=["#fdd835","#ffe082","#bbdefb","#c8e6c9"],ylim=(0,2.2),gen=(4.6,2.8))
q("deney_tasarimi","grafikli","orta",
"Gülay, özdeş dört mermer parçasını eşit hacimde dört farklı sıvıya bırakıyor ve bir gün sonra her parçanın kütle kaybını ölçüyor.\n\n**Gülay'ın deneyinde saf su bulunan kabın kullanılmasının amacı nedir?**",
["Asit bulunmayan bir ortamla karşılaştırma yapmak","Mermerin suda çözünerek aşındığını göstermek","Sabunlu suyun mermere etkisini artırmak","Limon suyunun mermere etkisini azaltmak"],
[None,"Saf suyun mermeri aşındırdığını sanır; grafikte saf sudaki kütle kaybı 0'dır.",
 "Saf su ayrı bir kaptadır; sabunlu suyla karışmaz.",
 "Saf su ayrı bir kaptadır; limon suyunu seyreltmez."],
"Grafikte limon suyu ve sirkedeki mermer parçaları kütle kaybetmiş, saf su ve sabunlu sudakiler kaybetmemiştir. Saf su kabı, asit içermeyen bir ortamda mermerin aşınmadığını göstererek bir karşılaştırma (kontrol) sağlar. Böylece kütle kaybının sıvının içindeki asitten kaynaklandığı sonucuna güvenle varılabilir.","P09",kurgu='KG11',islev='Öğrenci mermerin dört sıvıdaki kütle kaybını yalnız görselden alır.')
# 10
GEM["P10"]=("""Two panels side by side. Panel 1 (left): a closed glass bottle with a glass stopper containing a clear liquid, standing on a lab shelf, perfectly intact after a long time (a thin layer of dust on the stopper shows time passed). Panel 2 (right): a small metal tin can that contained the same clear liquid, now with a corroded, pitted surface and a small hole near the bottom from which a few drops are leaking onto the shelf; rust-coloured stains around the hole. No text, no numbers, no arrows.""",["Cam şişe","Metal kutu"])
q("deney_yorumlama","görselli","kolay",
"Bir laboratuvar deposunda aynı asit çözeltisi iki ayrı kapta uzun süre unutulmuştur. Depo sorumlusu kapları bulduğunda iki kabın durumunu karşılaştırıyor.\n\n**Sorumlunun gözlemine göre aşağıdaki sonuçlardan hangisine ulaşılır?**",
["Asit metal kutuyla tepkimeye girerek onu aşındırmış, camla tepkimeye girmemiştir.","Asit camla tepkimeye girmiş, metal kutuyla girmemiştir.","Asit iki kapla da aynı ölçüde tepkimeye girmiştir.","Metal kutu, içindeki asidin bazik olmasından dolayı aşınmıştır."],
[None,"Cam şişe sağlam kalmıştır; aşınan metal kutudur.",
 "Cam şişede hiçbir aşınma yoktur; iki kabın durumu farklıdır.",
 "Kaplarda asit çözeltisi vardır; aşınmanın nedeni asittir."],
"Çizimde cam şişe sağlam kalmış, metal kutu ise aşınıp delinmiştir. Asitler birçok metalle tepkimeye girerek onları aşındırır, camla ise tepkimeye girmez. Bu gözlem asitlerin neden metal kaplarda değil cam kaplarda saklandığını açıklar.","P10")
# 11
q("oncullu","öncüllü","kolay",
"Bir öğrenci, asitlerin maddelere etkisiyle ilgili şu gözlemleri listeliyor:\n\nI. Çinko parçası asit çözeltisine konunca gaz kabarcıkları çıkar.\nII. Altın yüzük asit çözeltisinde bekletilince aşınır.\nIII. Mermer parçası asit çözeltisine konunca köpürür.\n\n**Öğrencinin gözlemlerinden hangileri doğrudur?**",
ONC,["III de doğrudur; mermer asitle tepkimeye girip gaz çıkarır.","II yanlıştır; altın asitlerden etkilenmez.",None,"II yanlıştır; I ise doğrudur."],
"Çinko asitle tepkimeye girer ve hidrojen gazı çıkarır (I doğru). Mermer kalsiyum karbonat içerdiği için asitle tepkimeye girer, karbon dioksit gazı çıkararak köpürür (III doğru). Altın ise asitlerle tepkimeye girmeyen metallerdendir; bu nedenle II yanlıştır ve takılarda kullanılmasının nedenlerinden biri de budur.",sira=True,dogru="I ve III")
# 12
CIZ["P12"]=beherler([dict(sivi="renksiz",cisim="şerit",cisim_renk="#cfd8dc",kab=0,et="1\nMagnezyum"),dict(sivi="renksiz",cisim="şerit",cisim_renk="#e0e0e0",kab=14,et="2\nAlüminyum"),dict(sivi="renksiz",cisim="şerit",cisim_renk="#d08a5a",kab=0,et="3\nBakır")],baslik="Kuvvetli baz çözeltisi (sodyum hidroksit)",gen=(5.4,3.1))
q("deney_yorumlama","görselli","orta",
"Laboratuvarda gözlük ve eldiven takan Ahu, sodyum hidroksit çözeltisi bulunan üç behere üç farklı metal şerit bırakıyor.\n\n**Ahu'nun gözlemine göre aşağıdakilerden hangisi doğrudur?**",
["Baz, alüminyumla tepkimeye girmiş; magnezyum ve bakırla girmemiştir.","Baz üç metalle de tepkimeye girmiştir.","Bazlar hiçbir metalle tepkimeye girmez.","Baz magnezyumla tepkimeye girmiş, alüminyumla girmemiştir."],
[None,"Yalnız alüminyumlu beherde kabarcık oluşmuştur.",
 "Alüminyumlu beherdeki kabarcıklar bazın bu metalle tepkimeye girdiğini gösterir.",
 "Gözlem tersini gösterir; magnezyumlu beherde kabarcık yoktur."],
"Çizimde yalnız alüminyum şeridin çevresinde gaz kabarcıkları vardır; baz alüminyumla tepkimeye girmiştir. Magnezyum ve bakır şeritlerin çevresinde kabarcık görülmez. Bu gözlem bazların metallerin çoğuyla tepkimeye girmediğini ama alüminyum gibi bazı metalleri aşındırabildiğini gösterir; bu yüzden kuvvetli bazlar alüminyum kaplarda saklanmaz.","P12")
# 13
q("hata_bulma","bağlam","orta",
"Rapor yazan Kadir, deney sonucunu şöyle yorumluyor: \"Sirkeye koyduğum bakır tel bir gün sonra hiç değişmedi. Demek ki sirke asidik değildir.\"\n\n**Kadir'in yorumundaki hata aşağıdakilerden hangisidir?**",
["Bakırın değişmemesi, sirkenin asitliğini sınamaz.","Sirke bazik olduğu için bakır değişmemiştir.","Bakır tel bir gün yerine bir saat bekletilmelidir.","Bakır, asitle tepkimeye girdiğinde rengi değişmez."],
[None,"Sirke asetik asit içerir; bazik değildir.",
 "Süreyi kısaltmak sonucu değiştirmez; bakır sirkeyle tepkimeye girmez.",
 "Sorun rengin değişip değişmemesi değil, bakırın asitle tepkimeye girmemesidir."],
"Bakır, seyreltik asitlerle tepkimeye girmeyen metallerdendir; sirkeye konduğunda değişmemesi beklenen bir sonuçtur. Bu nedenle bakırın değişmemesi sirkenin asidik olmadığını göstermez. Kadir sirkenin asitliğini sınamak için magnezyum ya da çinko gibi asitle tepkimeye giren bir metal ya da bir ayraç kullanmalıydı.",kurgu='KG4')
# 14
CIZ["P14"]=cizgiler([0,1,2,3,4,5],[[0,18,32,42,48,50],[0,8,15,21,26,30],[0,0,0,0,0,0]],["Magnezyum","Çinko","Bakır"],"Süre (dakika)","Toplanan gaz (mL)",ylim=(0,55),gen=(5.2,3.0))
q("veri_yorumlama","grafikli","zor",
"Kimya kulübünde Orhan, aynı asit çözeltisine özdeş boyutta magnezyum, çinko ve bakır şeritler bırakıp her birinden çıkan gazı ayrı ayrı topluyor (temsilî veriler).\n\n**Orhan'ın grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
["Asitle en hızlı tepkimeye giren metal magnezyumdur.","Çinko asitle magnezyumdan daha hızlı tepkimeye girmiştir.","Bakır asitle en yavaş tepkimeye giren metaldir ama tepkime olmuştur.","Üç metalden de eşit miktarda gaz toplanmıştır."],
[None,"Her zaman aralığında çinkodan toplanan gaz magnezyumdan azdır.",
 "Bakır için toplanan gaz her zaman 0 mL'dir; tepkime hiç olmamıştır.",
 "5. dakikada magnezyumdan 50 mL, çinkodan 30 mL, bakırdan 0 mL gaz toplanmıştır."],
"Grafikte aynı sürede en çok gaz magnezyum şeritten toplanmıştır; örneğin 1. dakikada magnezyumdan 18 mL, çinkodan 8 mL gaz çıkmıştır. Bakır için çizgi hep 0'dadır; bakır bu asitle tepkimeye girmemiştir. C seçeneği bakırın \"yavaş\" tepkime verdiğini sanır; oysa hiç gaz çıkmaması tepkimenin olmadığını gösterir.","P14",kurgu='KG3',islev='Öğrenci metallerden çıkan gaz miktarlarını yalnız görselden alır.')
# 15
GEM["P15"]=("""Single panel: a car repair garage. Close-up of a mechanic's blue cotton work overalls hanging on a hook; on the trouser leg there are several small holes with brownish burnt edges, clearly eaten through the fabric. Below on the workbench, an old car battery with a corrosion hazard diamond icon (no letters) and a few drops of liquid on its top. No people visible except the overalls. No text, no numbers, no arrows.""",[])
q("neden_sonuc","görselli","orta",
"Oto tamircisi Mustafa Usta, iş tulumunun paçasında küçük delikler fark ediyor. Tulumu en son eski bir aküyü taşırken giydiğini hatırlıyor.\n\n**Tulumdaki deliklerin en olası nedeni aşağıdakilerden hangisidir?**",
["Aküden sızan sülfürik asidin kumaşı aşındırması","Aküden sızan bazın kumaştaki yağı çözmesi","Akünün ağırlığının kumaşı yırtması","Akünün elektriğinin kumaşı yakması"],
[None,"Akü sıvısı bazik değil asidiktir; yağ çözmek deliğe yol açmaz.",
 "Ağırlık yırtık açar; çizimdeki gibi kenarları yanık görünümlü küçük delikler oluşturmaz.",
 "Delikler akünün üzerindeki sıvı damlalarının değdiği yerlerdedir; elektrik bu iz bırakmaz."],
"Çizimde tulumdaki deliklerin kenarları kahverengi ve yanık görünümlüdür; akünün üstünde de sıvı damlaları vardır. Akülerde bulunan sülfürik asit kuvvetli bir asittir ve kumaşı aşındırarak delikler açar. Bu nedenle akülerle çalışırken eldiven, gözlük ve koruyucu kıyafet kullanılır.","P15")
# 16
q("varsayim","bağlam","zor",
"Bir müzede sergilenen tarihî bir alüminyum mutfak kabının temizliği için personel kuvvetli bazik bir temizleyici kullanmayı düşünüyor.\n\n**Personel bu temizleyiciyi kullansaydı aşağıdakilerden hangisinin olması beklenirdi?**",
["Temizleyici alüminyumla tepkimeye girer, kap aşınır ve zarar görürdü.","Temizleyici alüminyumla tepkimeye girmez, kap parlak ve sağlam kalırdı.","Temizleyici kabı kaplayarak onu asitlerden korurdu.","Temizleyici yalnız kabın üzerindeki yağı çözer, metali hiçbir koşulda etkilemezdi."],
[None,"Alüminyum, bazlarla tepkimeye giren metallerdendir.",
 "Bazik temizleyici koruyucu bir kaplama oluşturmaz; tersine metali aşındırır.",
 "Bazlar yağı çözer ama alüminyumla da tepkimeye girer; metal etkilenir."],
"Bazlar metallerin çoğuyla tepkimeye girmez, ancak alüminyum ve çinko gibi bazı metallerle tepkimeye girerek onları aşındırır. Kuvvetli bazik bir temizleyici alüminyum kabın yüzeyini aşındırır ve tarihî esere zarar verir. D seçeneği bazların yağ çözme özelliğini doğru verir, ama alüminyumla olan tepkimeyi gözden kaçırır.",kurgu='KG5')
# 17
CIZ["P17"]=kartlar([("1","Mermeri\naşındırır."),("2","Yağları\nçözer."),("3","Birçok metali\naşındırır."),("4","Saçı ve deriyi\nçözebilir."),("5","Yumurta kabuğunu\nçözer."),("6","Alüminyumla\ntepkimeye girer.")],sutun=3,gen=(5.4,2.5),h=.95,renk="#e8f5e9",kenar="#2e7d32")
q("siniflandirma","görselli","orta",
"Fen öğretmeni Leman Hanım, tahtaya asit ve bazların maddeler üzerindeki etkilerini yazdığı altı kart asıyor ve öğrencilerden bunları gruplamalarını istiyor.\n\n**Kartlardan hangileri yalnızca bazların etkilerini gösterir?**",
["2 ve 4","1 ve 5","3 ve 6","1 ve 3"],
[None,"Mermeri ve yumurta kabuğunu aşındırmak asitlerin etkisidir.",
 "6. kart bazlar için doğrudur ama 3. kart asitlerin etkisidir; alüminyum asitle de tepkimeye girer.",
 "1 ve 3 asitlerin etkileridir."],
"Mermeri aşındırmak (1), birçok metali aşındırmak (3) ve yumurta kabuğunu çözmek (5) asitlerin etkileridir. Yağları çözmek (2) ve saçı, deriyi çözebilmek (4) bazların etkileridir. Alüminyumla tepkimeye girmek (6) bazlar için doğrudur, ama alüminyum asitlerle de tepkimeye girdiği için bu kart yalnız bazlara özgü değildir.","P17")
# 18
GEM["P18"]=("""Two panels side by side, a kitchen setting. Panel 1 (left): a greasy oven tray with brown baked-on oil stains; a gloved hand sprays a clear liquid from a spray bottle (plain label with a simple drop icon) onto the stains. Panel 2 (right): the same tray a few minutes later, being wiped with a sponge; the wiped part is shiny and clean while the unwiped part still shows grease. No text, no numbers, no arrows.""",["1","2"])
q("gunluk_yasam","görselli","kolay",
"Fırın tepsisindeki yağ lekelerini temizleyen Yeşim Hanım, kullandığı spreyin etiketinde \"bazik içerik\" ibaresini görüyor.\n\n**Spreyin yağ lekesini temizleyebilmesinin nedeni aşağıdakilerden hangisidir?**",
["Bazların yağları çözmesi","Bazların metalleri parlatması","Asitlerin yağları çözmesi","Bazların tepsiyi aşındırması"],
[None,"Tepsinin temizlenmesi metalin parlatılması değil, yağın çözülmesidir.",
 "Sprey asidik değil baziktir; yağları çözme özelliği bazlara aittir.",
 "Temizlik tepsiyi aşındırarak değil, üzerindeki yağı çözerek gerçekleşir."],
"Çizimde bazik sprey sıkılan ve silinen bölge temizlenmiş, silinmeyen bölgede yağ kalmıştır. Bazlar yağlarla tepkimeye girerek onları suyla temizlenebilen maddelere dönüştürür; yağ çözücü ve sabunların temizleme gücü buradan gelir. Yeşim Hanım'ın eldiven kullanması, bazın aynı etkiyi cildin yağ tabakasına da yapabileceği içindir.","P18")
# 19
CIZ["P19"]=tablo(["Beher","Sıvı","Konan madde","Gözlem"],[["1","sirke","yumurta kabuğu","kabarcık oluştu"],["2","sirke","bakır tel","değişim yok"],["3","sabunlu su","yumurta kabuğu","değişim yok"],["4","sirke","mermer parçası","kabarcık oluştu"]],gen=(5.6,2.0))
q("hipotez_sinama","tablolu","zor",
"Cem, \"Asitler, içinde kalsiyum karbonat bulunan maddelerle tepkimeye girer.\" hipotezini sınamak için bir deney yapıyor ve gözlemlerini tabloya yazıyor. Yumurta kabuğu ve mermerin kalsiyum karbonat içerdiğini biliyor.\n\n**Cem'in tablosunda hipotezini sınamaya doğrudan katkı sağlayan beherler hangileridir?**",
["1, 3 ve 4","1 ve 2","2 ve 3","2, 3 ve 4"],
[None,"2. beherdeki bakır kalsiyum karbonat içermez; hipotezin konusu değildir.",
 "2. beher hipotezle ilgili değildir; 1 ve 4 ise asidin kalsiyum karbonatla tepkimesini gösterir.",
 "2. beherdeki bakır hipotezle ilgili değildir; 1. beher ise gereklidir."],
"1 ve 4. beherlerde asidik sirke, kalsiyum karbonat içeren yumurta kabuğu ve mermerle kabarcık oluşturmuştur; bu gözlemler hipotezi destekler. 3. beher, aynı yumurta kabuğunun asit olmayan bir ortamda (sabunlu su) değişmediğini gösterir ve karşılaştırma sağlar. 2. beherdeki bakır kalsiyum karbonat içermediği için hipotezle doğrudan ilgili değildir.","P19")
# 20
q("olumsuz_kok","uzun şıklı","kolay",
"Buse, asitlerin maddelere etkisini anlatan bir poster için dört örnek yazıyor. Arkadaşı, örneklerden birinin bu postere uygun olmadığını söylüyor.\n\n**Buse'nin örneklerinden hangisi postere <u>uygun değildir</u>?**",
["Lavabo açıcının gider borusundaki saçları çözmesi","Limon suyu damlatılan mermerin köpürmesi","Tuz ruhunun demir üzerindeki pası çözmesi","Gazlı içeceklerin diş minesini aşındırması"],
[None,"Limon suyu asidiktir; mermerle tepkimeye girer.",
 "Tuz ruhu hidroklorik asittir; pası çözer.",
 "Gazlı içecekler asidiktir; mineyi aşındırır."],
"Limon suyunun mermeri köpürtmesi, tuz ruhunun pası çözmesi ve gazlı içeceklerin diş minesini aşındırması asitlerin etkileridir. Lavabo açıcının saçları çözmesi ise bazların etkisidir; lavabo açıcılar sodyum hidroksit gibi kuvvetli bazlar içerir. Güçlü bir temizlik etkisi olduğu için lavabo açıcının asit sanılması yaygın bir yanılgıdır.",kurgu='KG8')
# 21
CIZ["P21"]=beherler([dict(sivi="renksiz",cisim="parça",cisim_renk="#eceff1",kab=12,et="K\nMermer"),dict(sivi="renksiz",cisim="parça",cisim_renk="#eceff1",kab=0,et="L\nMermer"),dict(sivi="renksiz",cisim="yumurta",cisim_renk="#f5e6c8",kab=10,et="M\nYumurta")],gen=(5.4,3.0))
q("deney_yorumlama","görselli","zor",
"Bir öğretmen K, L ve M beherlerine üç farklı renksiz sıvı koyuyor: sirke, saf su ve seyreltik hidroklorik asit. Hangi sıvının hangi beherde olduğunu söylemiyor ve beherlere mermer parçaları ile bir yumurta bırakıyor.\n\n**Öğretmenin beherlerine göre saf suyun bulunduğu beher hangisidir?**",
["L","K","M","K ve M"],
[None,"K'deki mermerin çevresinde kabarcıklar vardır; sıvı asidiktir.",
 "M'deki yumurtanın çevresinde kabarcıklar vardır; sıvı asidiktir.",
 "Saf su tek bir beherdedir; K ve M'de gaz çıkışı vardır."],
"K'de mermer, M'de yumurta kabuğu kabarcık çıkararak tepkimeye girmiştir; bu beherlerdeki sıvılar asidiktir (sirke ve hidroklorik asit). L'deki mermerin çevresinde hiç kabarcık yoktur; bu beherdeki sıvı mermerle tepkimeye girmeyen saf sudur. Sirke ile hidroklorik asidin hangisinin K'de, hangisinin M'de olduğu ise bu gözlemle ayırt edilemez.","P21")
# 22
GEM["P22"]=("""Single panel: a chemistry teacher in a lab demonstrates a gas test. A test tube clamped on a stand contains a magnesium ribbon in clear acid with many bubbles; a second inverted test tube is held over its mouth to collect the gas. The teacher brings a burning wooden splint to the mouth of the inverted tube; a small bright flash and a puff at the mouth are drawn with short lines (no letters). Students watch from behind safety glass. No text, no numbers.""",[])
q("deney_yorumlama","görselli","zor",
"Kimya öğretmeni Halit Bey, magnezyum şeridin asitle tepkimesinden çıkan gazı bir tüpte topluyor ve tüpün ağzına yanan bir kıymık yaklaştırıyor; küçük bir patlama sesi duyuluyor.\n\n**Halit Bey'in deneyine göre magnezyumla asidin tepkimesinden çıkan gaz hangisidir?**",
["Hidrojen","Karbon dioksit","Oksijen","Su buharı"],
[None,"Karbon dioksit asidin mermer ya da yumurta kabuğuyla tepkimesinde çıkar ve alevi söndürür.",
 "Oksijen alevi parlatır ama küçük bir patlama sesi oluşturmaz; ayrıca bu tepkimede çıkmaz.",
 "Su buharı yanan kıymığa böyle bir tepki vermez."],
"Asitler magnezyum, çinko gibi metallerle tepkimeye girdiğinde hidrojen gazı açığa çıkar. Hidrojen yanıcı bir gazdır; tüpün ağzına yanan kıymık yaklaştırıldığında küçük bir patlama sesi duyulur. Karbon dioksit de asit tepkimelerinde çıkan bir gazdır, ama metallerle değil kalsiyum karbonatlı maddelerle oluşur ve alevi söndürür.","P22")
# 23
q("dy_dizisi","öncüllü","orta",
"Fen şenliğinde ziyaretçiler, dört deneyin sonucunu önceden tahmin edip karta doğru (D) ya da yanlış (Y) yazıyor:\n\n• Midye kabuğu asit çözeltisine konunca kabarcık çıkar.\n• Yağlı bez, bazik suda asitli sudakinden daha iyi temizlenir.\n• Alüminyum folyo yalnız asitte kabarcık çıkarır, kuvvetli bazda değişmez.\n• Seyreltik asitte bekleyen altın kolyenin kütlesi değişmez.\n\n**Bütün tahminleri doğru olan Necla'nın kartında hangi dizi yazmaktadır?**",
["D, D, Y, D","D, D, D, D","Y, D, Y, D","D, Y, Y, D"],
[None,"Bazların hiçbir metalle tepkimeye girmediğini sanır; kuvvetli bazlar alüminyumla tepkimeye girip gaz çıkarır.",
 "Midye kabuğunun kalsiyum karbonat içerdiğini gözden kaçırır; kabuk asitle tepkimeye girip kabarcık çıkarır.",
 "Yağı asitlerin çözdüğünü sanır; yağları çözen bazlardır."],
"Midye kabuğu kalsiyum karbonat içerir; asitle tepkimeye girip gaz çıkarır (D). Bazlar yağları çözdüğü için yağlı bez bazik suda daha iyi temizlenir (D). Alüminyum hem asitlerle hem kuvvetli bazlarla tepkimeye girer; üçüncü tahmin yanlıştır (Y). Altın seyreltik asitlerden etkilenmez, kütlesi değişmez (D).",kurgu="KG5")
# 24
CIZ["P24"]=ciftcubuk(["Mermer","Demir\nçivi","Altın\nyüzük","Bakır\ntel"],[2.4,0.8,0,0],[0,0,0,0],"Sirkede","Sabunlu suda","Bir haftada kütle kaybı (g)",ylim=(0,3),gen=(5,2.9))
q("veri_yorumlama","grafikli","orta",
"Proje ödevi hazırlayan Pakize, dört farklı maddeyi bir hafta boyunca sirkede, özdeşlerini de sabunlu suda bekletiyor ve kütle kayıplarını grafikte gösteriyor (temsilî veriler).\n\n**Pakize'nin grafiğine göre aşağıdakilerden hangisi doğrudur?**",
["Sirke mermeri ve demiri aşındırmış, altın ve bakırı aşındırmamıştır.","Sabunlu su mermeri sirkeden daha çok aşındırmıştır.","Sirke dört maddeyi de aşındırmıştır.","Demir çivi en çok kütle kaybeden maddedir."],
[None,"Sabunlu sudaki bütün kütle kayıpları 0'dır.",
 "Altın yüzük ve bakır telin sirkedeki kütle kaybı 0'dır.",
 "En çok kütle kaybeden madde mermerdir (2,4 g)."],
"Grafikte sirkede mermer 2,4 g, demir çivi 0,8 g kütle kaybetmiş; altın yüzük ve bakır tel kütle kaybetmemiştir. Sabunlu sudaki hiçbir madde kütle kaybetmemiştir. Bu veriler asitlerin mermeri ve bazı metalleri aşındırdığını, altın ve bakır gibi metalleri ise aşındırmadığını gösterir.","P24")
# 25
GEM["P25"]=("""Single panel: an old rusty iron garden gate hinge. A worker wearing rubber gloves and safety goggles brushes a clear liquid from a small plastic bottle (corrosion hazard diamond icon, no letters) onto the rust with a small brush. The brushed part of the hinge shows the clean grey metal surface, while the unbrushed part is still orange-brown and rusty. No text, no numbers, no arrows.""",[])
q("gunluk_yasam","görselli","orta",
"Bahçe kapısının paslanmış menteşesini temizleyen bir usta, fırçayla bir sıvı sürüyor; sıvının sürüldüğü yerde pas çözülüp metal ortaya çıkıyor.\n\n**Ustanın kullandığı sıvı ve dikkat etmesi gereken nokta hangi seçenekte doğru verilmiştir?**",
["Seyreltik asit; uzun süre bırakılırsa demirin kendisini de aşındırabilir.","Kuvvetli baz; pası çözdükten sonra demiri korur.","Saf su; pası çözer ve hiçbir zarar vermez.","Seyreltik asit; demirle hiç tepkimeye girmediği için güvenle uzun süre bırakılabilir."],
[None,"Pas çözücüler asidiktir; bazlar demiri korumaz.",
 "Saf su pası çözmez; tersine demirin paslanmasına katkıda bulunur.",
 "Asitler demirle tepkimeye girer; sıvı uzun süre bırakılırsa metal de aşınır."],
"Çizimde sıvının sürüldüğü yerde pas çözülmüş ve gri metal ortaya çıkmıştır; pas sökücüler tuz ruhu gibi seyreltik asitler içerir. Asitler demirle de tepkimeye girdiği için sıvı uzun süre bırakılırsa menteşenin kendisi de aşınır; bu yüzden işlemden sonra yüzey yıkanmalıdır. Ustanın eldiven ve gözlük kullanması da asidin cilde ve göze zarar verebileceği içindir.","P25")
# 26
q("karsilastirma","bağlam","orta",
"Fen dersinde Ozan, asitlerin ve bazların maddelere etkilerini iki sütunlu bir tabloya yazıyor. Etkilerden birini iki sütuna da yazması gerektiğini fark ediyor.\n\n**Ozan'ın iki sütuna da yazması gereken etki hangisidir?**",
["Alüminyumu aşındırmak","Mermeri aşındırmak","Yağları çözmek","Yumurta kabuğunu çözmek"],
[None,"Mermeri aşındırmak yalnız asitlerin etkisidir.",
 "Yağları çözmek bazların etkisidir.",
 "Yumurta kabuğunu çözmek asitlerin etkisidir."],
"Asitler magnezyum, çinko, demir, alüminyum gibi birçok metalle tepkimeye girerek hidrojen gazı çıkarır. Bazlar da alüminyum ve çinko gibi bazı metallerle tepkimeye girerek gaz çıkarır. Mermeri ve yumurta kabuğunu aşındırmak asitlere, yağları çözmek bazlara özgü etkilerdir.",kurgu='KG2')
# 27
CIZ["P27"]=tablo(["Deneme","Asit çözeltisi (mL)","Metal","Metal şeridin boyu (cm)","Gaz çıkışı"],[["1","50","çinko","3","yavaş"],["2","50","magnezyum","3","hızlı"],["3","100","magnezyum","6","çok hızlı"],["4","50","bakır","3","yok"]],gen=(6,2.0))
q("hata_bulma","tablolu","zor",
"Ercan, \"Metalin türü, asitle tepkimenin hızını etkiler.\" sorusunu araştırıyor ve dört denemenin sonucunu tabloya yazıyor. Raporunda 3. denemeyi de kullanarak \"Magnezyum en hızlı tepkime veren metaldir.\" sonucuna varıyor.\n\n**Ercan'ın 3. denemeyi karşılaştırmaya katmasının hatası nedir?**",
["3. denemede asit miktarı ve şeridin boyu da değişmiştir.","3. denemede bakır kullanılmalıydı.","3. denemede gaz çıkışı ölçülmemiştir.","3. denemede asit yerine baz kullanılmıştır."],
[None,"Bakır 4. denemede zaten kullanılmıştır; 3. denemenin sorunu metal türü değildir.",
 "Tabloda 3. denemenin gaz çıkışı \"çok hızlı\" olarak kaydedilmiştir.",
 "Tablo başlığında bütün denemelerde asit çözeltisi kullanıldığı görülmektedir."],
"Metal türünün etkisini görmek için asit miktarı ve şerit boyu sabit tutulmalı, yalnız metal değiştirilmelidir. 1, 2 ve 4. denemelerde asit 50 mL, şerit 3 cm'dir; 3. denemede ise asit 100 mL, şerit 6 cm'dir. 3. denemedeki \"çok hızlı\" gaz çıkışı metal türünden değil, artan miktarlardan da kaynaklanabilir; doğru karşılaştırma 1, 2 ve 4. denemelerle yapılmalıdır.","P27",kurgu='KG11',islev='Öğrenci denemelerdeki asit miktarı ve şerit boyunu yalnız görselden alır.')
# 28
GEM["P28"]=("""Single panel: a home kitchen sink. A person (adult, apron) is pouring white vinegar from a bottle onto a stainless steel tap that has white chalky limescale deposits around its base; where the vinegar touches the white deposits, small foaming bubbles appear. A folded cloth lies beside the tap. No text, no numbers, no arrows.""",[])
q("gunluk_yasam","görselli","kolay",
"Musluğun dibinde biriken beyaz kireç tabakasını temizleyen Fadime Hanım, üzerine sirke döktüğünde kirecin köpürdüğünü görüyor.\n\n**Fadime Hanım'ın gözlemi için aşağıdakilerden hangisi doğrudur?**",
["Sirkedeki asit kireçle tepkimeye girmiş ve gaz çıkmıştır.","Sirkedeki baz kireçle tepkimeye girmiş ve gaz çıkmıştır.","Sirke musluğun metaliyle tepkimeye girmiştir.","Sirke kireci yalnızca ıslatmış, köpük havadan oluşmuştur."],
[None,"Sirke bazik değil asidiktir.",
 "Kabarcıklar kirecin bulunduğu yerde oluşmuştur; paslanmaz çelik musluk sirkeden etkilenmez.",
 "Köpürme ıslanmadan değil, tepkimede çıkan gazdan kaynaklanır."],
"Çizimde sirke kireç birikintisine değdiğinde köpürme görülür. Kireç kalsiyum karbonat içerir; sirkedeki asetik asit bu maddeyle tepkimeye girer ve karbon dioksit gazı çıkar, böylece kireç çözülür. Bu tepkime mermer ve yumurta kabuğunda görülen tepkimeyle aynı türdendir.","P28")
# 29
q("varsayim","uzun şıklı","zor",
"Laboratuvarda yanlışlıkla bir miktar kuvvetli asit bir öğrencinin pamuklu önlüğüne ve elindeki alüminyum folyoya sıçrıyor; öğretmen hemen gerekli önlemi alıyor.\n\n**Öğretmen hiçbir önlem almasaydı bir süre sonra aşağıdakilerden hangisinin gözlenmesi beklenirdi?**",
["Önlükte asidin sıçradığı yerlerde delikler oluşur, alüminyum folyo aşınır.","Önlük sağlam kalır, alüminyum folyo ise parlaklaşır.","Önlük ve folyoda hiçbir değişiklik olmaz.","Önlükteki lekeler maviye döner, folyo kalınlaşır."],
[None,"Asit alüminyumla tepkimeye girer; folyo parlaklaşmaz, aşınır.",
 "Kuvvetli asit kumaşı ve alüminyumu aşındırır; değişim olur.",
 "Asit bir ayraç değildir; önlüğü maviye boyamaz, folyoya da madde eklemez."],
"Kuvvetli asitler kumaşı aşındırarak delikler açar ve alüminyum gibi metallerle tepkimeye girerek onları aşındırır. Önlem alınmasaydı önlükte delikler oluşur, folyo da aşınırdı. Bu nedenle asit sıçradığında bölge hemen bol suyla yıkanır ve öğretmene haber verilir.")
# 30
CIZ["P71"]=cizgiler([0,1,2,3,4,5,6],[[10,9.3,8.7,8.2,8.2,8.2,8.2]],[""],"Süre (gün)","Mermer parçasının kütlesi (g)",ylim=(7.5,10.5),gen=(5.2,3),xt=[0,1,2,3,4,5,6])
q("karsilastirma","grafikli","zor",
"Heykeltıraş Kemal Bey, sirke dolu bir kaba bıraktığı mermer parçasını her gün çıkarıp kurutuyor, tartıyor ve kaba geri koyuyor (temsilî veriler). Çırağı bir gün kapta bir değişiklik yapıyor ama bunu ustasına söylemiyor.\n\n**Çırağın yaptığı değişiklik aşağıdakilerden hangisi olabilir?**",
["3. günde sirkeyi boşaltıp kaba saf su koymuştur.",
 "3. günde kaptaki sirkeye daha asidik bir sıvı eklemiştir.",
 "1. günde sirkeyi boşaltıp kaba saf su koymuştur.",
 "3. günde mermer parçasını küçük parçalara ayırmıştır."],
[None,"Asitliğin artmasının aşınmayı durdurduğunu sanır; daha asidik sıvıda kütle daha hızlı azalırdı.",
 "Çizginin yatay olduğu günü yanlış okur; 1. ile 3. gün arasında kütle azalmayı sürdürmüştür.",
 "Parçalamanın tepkimeyi durdurduğunu sanır; asitle temas eden yüzey büyüdüğü için kütle daha hızlı azalırdı."],
"Grafikte kütle ilk üç gün 10 g'dan 8,2 g'a inmiştir; sirkedeki asit mermeri aşındırmıştır. 3. günden sonra kütle 8,2 g'da kalmıştır, yani aşınma durmuştur. Aşınmanın durması için asidin ortamdan kalkması gerekir; sirkenin yerine saf su konması bunu açıklar.","P71",kurgu="KG6",islev="Öğrenci kütlenin hangi günden sonra değişmediğini yalnız görselden alır.")
# 31
q("neden_sonuc","bağlam","orta",
"Lavabo açıcı kullanan bir kişi eldiven takmadığı için ellerinde bir kayganlık hissediyor ve kısa süre sonra cildi kızarıyor.\n\n**Bu durumun nedeni aşağıdakilerden hangisidir?**",
["Lavabo açıcıdaki baz, cildin yağ ve protein yapısını çözmeye başlamıştır.","Lavabo açıcıdaki asit, ciltle tepkimeye girerek gaz çıkarmıştır.","Lavabo açıcı nötr olduğu için cildi yalnızca ıslatmıştır.","Lavabo açıcının soğuk olması cildi kızartmıştır."],
[None,"Lavabo açıcı asidik değil baziktir; ayrıca ciltte gaz çıkışı gözlenmemiştir.",
 "Lavabo açıcı nötr değil kuvvetli baziktir; kızarıklık bir tahriş belirtisidir.",
 "Kızarıklık sıcaklıktan değil, bazın cilde etkisinden kaynaklanır."],
"Lavabo açıcılar sodyum hidroksit gibi kuvvetli bazlar içerir. Bazlar yağları ve protein yapılı maddeleri çözdüğü için cildin yüzeyini de çözmeye başlar; bu sırada kayganlık hissedilir ve cilt tahriş olarak kızarır. Bu nedenle bazik temizlik ürünleri eldivenle kullanılmalıdır.")
# 32
CIZ["P32"]=agac(["Seyreltik asitler bakırla tepkimeye girip hidrojen gazı çıkarır.",
 "Bazlar yağları çözer.",
 "....................  ?  ...................."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="orta",g="P32",kurgu="KG9",
 k="Metal işleri atölyesindeki güvenlik köşesine asılan ağaçta III. ifadenin yazılı olduğu etiket düşmüş. Ustabaşı, hiç yanılmayan çırağın 6. çıkışa ulaştığını hatırlıyor.\n\n**Düşen etikette hangi ifade yazıyor olabilir?**",
 s=["Seyreltik asitler altınla tepkimeye girer.",
 "Kuvvetli bazlar cilde zarar verir.",
 "Asitler mermeri aşındırır.",
 "Çinko, asitlerle tepkimeye girince gaz çıkar."],
 cel=[None,
 "Kuvvetli bazlar cildi tahriş eder; ifade doğru olduğundan hatasız yol 5. çıkışa giderdi.",
 "Mermer asitle tepkimeye girip aşınır; doğru olan bu ifadede D dalı izlenir ve 6. çıkışa varılmaz.",
 "Çinko ile asidin tepkimesinde hidrojen gazı çıkar; ifade doğru olduğu için yol 5. çıkışta biterdi."],
 coz="6. çıkışın yolu Y, D, Y'dir. Bakır seyreltik asitlerle tepkimeye girmez (I: Y), bazlar yağları çözer (II: D). III. ifadede Y denmesi için ifadenin yanlış olması gerekir. Altın da seyreltik asitlerle tepkimeye girmeyen bir metaldir; yanlış olan ifade budur.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 33
GEM["P33"]=("""Single panel: a seaside scene. A girl holds a large white seashell in her palm; next to her on a rock there is a small glass of clear vinegar into which a broken piece of the same kind of shell has been dropped; small gas bubbles rise from the shell piece. A boy with a notebook kneels beside her. No text, no numbers, no arrows.""",[])
q("hipotez_sinama","görselli","kolay",
"Sahilde deniz kabukları toplayan Nermin, kabukların da yumurta kabuğu gibi kalsiyum karbonat içerdiğini öğreniyor ve bir hipotez kuruyor. Bir kabuk parçasını sirkeye attığında kabarcıklar çıktığını görüyor.\n\n**Nermin'in gözleminin desteklediği hipotez aşağıdakilerden hangisidir?**",
["Deniz kabukları asitlerle tepkimeye girer.","Deniz kabukları bazlarla tepkimeye girer.","Deniz kabukları suda çözünür.","Deniz kabukları hiçbir maddeyle tepkimeye girmez."],
[None,"Sirke asidiktir; gözlem bazlarla ilgili bilgi vermez.",
 "Kabarcık oluşumu çözünme değil, gaz çıkaran bir tepkimedir; ayrıca deneyde saf su kullanılmamıştır.",
 "Kabarcıkların çıkması bir tepkime olduğunu gösterir."],
"Çizimde sirkeye atılan kabuk parçasından gaz kabarcıkları çıkmaktadır. Sirke asidik olduğuna göre bu gözlem deniz kabuklarının asitlerle tepkimeye girdiği hipotezini destekler; kalsiyum karbonat içeren maddeler asitle karbon dioksit çıkarır. Gözlem bazlar hakkında bilgi vermez; B seçeneğindeki hipotezi sınamak için bazik bir sıvı da denenmelidir.","P33",kurgu='KG18',islev='Öğrenci kabuk parçasındaki kabarcıkları yalnız görselden alır.')
# 34
q("karar_tasarim","bağlam","orta",
"Tarihî bir caminin mermer avlusunu temizleyecek ekip, iki temizleyiciden birini seçecek: X (asidik kireç sökücü) ve Y (nötr temizleyici).\n\n**Ekibin seçmesi gereken temizleyici ve gerekçesi hangi seçenekte doğru verilmiştir?**",
["Y; çünkü asidik temizleyici mermerle tepkimeye girerek onu aşındırır.","X; çünkü asidik temizleyici mermeri parlatır.","X; çünkü asitler mermerle tepkimeye girmez.","Y; çünkü nötr temizleyici mermerle tepkimeye girerek onu korur."],
[None,"Asit mermeri parlatmaz; aşındırır.",
 "Asitler mermerle tepkimeye girer; gerekçe yanlıştır.",
 "Seçim doğru ama gerekçe yanlıştır; nötr temizleyici mermerle tepkimeye girmediği için güvenlidir."],
"Mermer kalsiyum karbonat içerir ve asitlerle tepkimeye girerek aşınır; asidik kireç sökücü tarihî mermere kalıcı zarar verir. Nötr temizleyici mermerle tepkimeye girmediği için güvenle kullanılabilir. D seçeneği doğru temizleyiciyi seçer, ama onun mermerle tepkimeye girdiğini söyleyerek gerekçeyi yanlış kurar.",kurgu='KG8')
# 35
CIZ["P72"]=sema(["Yağmur suyu\nhavadaki gazla\nhafif asidik\nolur","Su, kireç\ntaşının\nçatlaklarına\nsızar","?","Çatlaklar\nyüzyıllar içinde\ngenişler, mağara\noluşur"],gen=(6,1.6),w=1.9,h=1.25,renk="#e1f5fe",kenar="#0277bd")
q("surec_siralama","görselli","kolay",
"Mağara gezisine katılan Recep, kireç taşı bölgelerinde mağaraların nasıl oluştuğunu anlatan panoyu fotoğraflıyor. Panodaki kutulardan birinin yazısı silinmiştir.\n\n**Recep'in panosundaki soru işaretli kutuya hangisi yazılmalıdır?**",
["Asidik su kireç taşıyla tepkimeye girip onu aşındırır.",
 "Bazik su kireç taşının içindeki yağları çözüp taşır.",
 "Kireç taşı suyu emerek şişer ve büyür.",
 "Kireç taşı suyun içinde ısınarak erir."],
[None,"Bazların yağ çözme etkisini kireç taşına uygular; önceki kutuda su asidiktir ve taşta yağ yoktur.",
 "Taşın büyüdüğünü sanır; son kutuda çatlaklar genişlemiştir, yani taş madde kaybetmiştir.",
 "Tepkimeyi erime sayar; kireç taşı yağmur suyunun sıcaklığında erimez."],
"İlk kutuda yağmur suyu hafif asidik olmuştur, ikinci kutuda bu su çatlaklara sızmıştır. Kireç taşı kalsiyum karbonattır ve asitlerle tepkimeye girerek aşınır. Aşınma yüzyıllarca sürünce çatlaklar genişler; son kutudaki mağara böyle oluşur.","P72",kurgu="KG17",islev="Öğrenci olayın öteki basamaklarını yalnız görselden alır.")
# 36
GEM["P36"]=("""Two panels side by side. Panel 1 (left): an aluminium cooking pot on a kitchen counter next to a bottle of strong drain cleaner (corrosion hazard diamond icon, no letters); a person is about to pour the drain cleaner into the pot. Panel 2 (right): the same kind of aluminium pot with its inner surface dull, pitted and covered with small bubbles where the strong basic liquid touches it. No text, no numbers, no arrows.""",["1","2"])
q("gunluk_yasam","görselli","zor",
"Bir aile, evde kullandığı kuvvetli bazik lavabo açıcıyı alüminyum bir tencereye aktarmayı düşünüyor. Komşuları bunun sonucunu daha önce yaşadığını anlatıp ikinci çizimi gösteriyor.\n\n**Aile için en uygun saklama kabı ve gerekçesi hangi seçenekte doğru verilmiştir?**",
["Uygun plastik kap; çünkü kuvvetli baz alüminyumla tepkimeye girer.","Alüminyum tencere; çünkü bazlar metallerle tepkimeye girmez.","Çinko kap; çünkü çinko bazla tepkimeye girmez.","Alüminyum tencere; çünkü kabarcıklar bazın etkisini azaltır."],
[None,"İkinci çizimde alüminyum tencere bazla tepkimeye girip aşınmıştır.",
 "Çinko da bazlarla tepkimeye giren metallerdendir.",
 "Kabarcıklar tepkimenin olduğunu gösterir; kabın aşındığının kanıtıdır."],
"İkinci çizimde kuvvetli bazın değdiği alüminyum yüzey matlaşmış, çukurlaşmış ve kabarcıklar oluşmuştur; baz alüminyumla tepkimeye girmiştir. Bazlar alüminyum ve çinko gibi bazı metallerle tepkimeye girdiği için bu metallerden yapılmış kaplarda saklanmamalıdır. Lavabo açıcılar üreticinin kullandığı uygun plastik kaplarda saklanır.","P36")
# 37
q("oncullu","öncüllü","zor",
"Bir öğrenci, asit ve bazların maddeler üzerindeki etkileriyle günlük hayattaki uygulamaları eşleştiriyor:\n\nI. Asitlerin pası çözmesi → Demir eşyalardaki pasın tuz ruhuyla temizlenmesi\nII. Bazların yağları çözmesi → Fırın tepsisinin yağ çözücüyle temizlenmesi\nIII. Asitlerin mermeri aşındırması → Mermer tezgâhın kireç sökücüyle temizlenmesi önerisi\n\n**Öğrencinin eşleştirmelerinden hangileri doğrudur?**",
ONC,["II de doğrudur; bazların yağı çözmesi tepsinin temizlenmesini açıklar.",None,"III yanlıştır; asitlerin mermeri aşındırması, mermerin kireç sökücüyle temizlenmemesi gerektiğini gösterir.","I de doğrudur; III ise yanlıştır."],
"Tuz ruhu gibi asitler pası çözer (I doğru); yağ çözücü gibi bazlar fırın tepsisindeki yağı temizler (II doğru). Asitlerin mermeri aşındırması ise mermer tezgâhın asidik kireç sökücüyle temizlenmesini önermek için değil, tam tersine bunun yapılmaması gerektiğini göstermek için kullanılır. III'teki eşleştirme etkiyi doğru verir ama sonucu ters bağlar.",sira=True,dogru="I ve II")
# 38
CIZ["P38"]=beherler([dict(sivi="renksiz",cisim="şerit",cisim_renk="#cfd8dc",kab=14,et="1\nAsit + Mg"),dict(sivi="renksiz",cisim="parça",cisim_renk="#eceff1",kab=10,et="2\nAsit + mermer"),dict(sivi="renksiz",cisim="şerit",cisim_renk="#e0e0e0",kab=12,et="3\nBaz + Al")],gen=(5.4,3.0))
q("karsilastirma","görselli","zor",
"Laboratuvarda üç beherde gaz çıkışı gözleniyor. Öğretmen, çıkan gazların hepsinin aynı olmadığını söylüyor.\n\n**Beherlerden çıkan gazlar hangi seçenekte doğru eşleştirilmiştir?**",
["1: hidrojen, 2: karbon dioksit, 3: hidrojen","1: karbon dioksit, 2: hidrojen, 3: hidrojen","1: hidrojen, 2: hidrojen, 3: karbon dioksit","1: hidrojen, 2: karbon dioksit, 3: karbon dioksit"],
[None,"Asit ile metal tepkimesinde hidrojen, asit ile mermer tepkimesinde karbon dioksit çıkar; ilk ikisi yer değiştirmiştir.",
 "Mermer kalsiyum karbonat içerir; asitle tepkimesinde karbon dioksit çıkar. Baz ile alüminyumdan hidrojen çıkar.",
 "Baz ile alüminyumun tepkimesinde karbon dioksit değil hidrojen çıkar."],
"1. beherde asit magnezyumla tepkimeye girmiş ve hidrojen gazı çıkmıştır. 2. beherde asit, kalsiyum karbonat içeren mermerle tepkimeye girmiş ve karbon dioksit gazı çıkmıştır. 3. beherde baz alüminyumla tepkimeye girmiş ve yine hidrojen gazı çıkmıştır; metallerle olan tepkimelerde çıkan gaz hidrojendir.","P38")
# 39
q("deney_tasarimi","uzun şıklı","zor",
"Selahattin, \"Suyun bazlığı arttıkça yağ lekesi daha iyi temizlenir.\" hipotezini sınamak istiyor. Elinde yağ sürülmüş bezler ve pH değerleri 8, 10 ve 12 olan sular var.\n\n**Selahattin'in hipotezini sınayan deney aşağıdakilerden hangisidir?**",
["Eşit lekeli üç bezi pH 8, 10 ve 12 olan suların eşit miktarlarında aynı süre bekletmek",
 "Eşit lekeli üç bezi pH 10 olan suyun farklı miktarlarında aynı süre bekletmek",
 "Eşit lekeli üç bezi pH 8 suda 1, pH 10 suda 2, pH 12 suda 3 saat bekletmek",
 "Az, orta ve çok lekeli üç bezi sırayla pH 8, 10 ve 12 olan sularda aynı süre bekletmek"],
[None,"pH değerini sabit tutar; değişen suyun miktarıdır, bazlığın etkisi görülmez.",
 "pH ile süreyi birlikte değiştirir; temizlenme farkı süreden de kaynaklanabilir.",
 "pH ile leke miktarını birlikte değiştirir; fark lekenin büyüklüğünden de kaynaklanabilir."],
"Hipotezde değiştirilen değişken suyun bazlığı, yani pH değeridir. Lekenin büyüklüğü, su miktarı ve süre aynı tutulmalıdır. Yalnız pH değerinin 8, 10 ve 12 olarak değiştirildiği deneyde temizlenme farkı bazlığa bağlanabilir.",kurgu="KG11")
# 40
CIZ["P40"]=cubuklar(["Su","Sabunlu\nsu","Karbonatlı\nsu","Sirke"],[10,85,70,12],"Temizlenen yağ (%)",renk=["#bbdefb","#c8e6c9","#dcedc8","#ffe082"],ylim=(0,100),gen=(4.8,2.8))
q("veri_yorumlama","grafikli","kolay",
"Bir deterjan fabrikasının laboratuvarında özdeş yağlı bezler dört farklı sıvıyla aynı sürede yıkanıyor ve temizlenen yağ yüzdesi ölçülüyor (temsilî veriler).\n\n**Laboratuvarın grafiğine göre yağı en iyi temizleyen sıvıların ortak özelliği nedir?**",
["Bazik olmaları","Asidik olmaları","Nötr olmaları","Renksiz olmaları"],
[None,"Sirke asidiktir ve yağın yalnız %12'sini temizlemiştir.",
 "Nötr su yağın yalnız %10'unu temizlemiştir.",
 "Su ve sirke de renksizdir ama yağı az temizlemiştir; renk belirleyici değildir."],
"Grafikte sabunlu su yağın %85'ini, karbonatlı su %70'ini temizlemiştir; su ve sirke ise yalnız %10 ve %12 temizlemiştir. Sabunlu su ve karbonatlı suyun ortak özelliği bazik olmalarıdır. Bazlar yağları çözdüğü için temizlik ürünlerinin çoğu bazik özellik gösterir.","P40")
# 41
GEM["P41"]=("""Single panel: a jewellery shop workshop. A jeweller wearing goggles and gloves uses a dropper to put one drop of a clear liquid on a small gold ring held in tongs over a ceramic dish; the ring remains shiny and unchanged. Next to it on the dish lies a small piece of grey zinc metal on which a drop of the same liquid has been put, with clear gas bubbles and a dull spot where the drop sits. No text, no numbers, no arrows.""",["Altın yüzük","Çinko parçası"])
q("deney_yorumlama","görselli","kolay",
"Bir kuyumcu, bir yüzüğün gerçek altın olup olmadığını anlamak için yüzüğe ve karşılaştırma amacıyla bir çinko parçasına aynı asit damlasını damlatıyor.\n\n**Kuyumcunun gözlemi aşağıdakilerden hangisini gösterir?**",
["Asit çinkoyla tepkimeye girmiş, altınla girmemiştir.","Asit altınla tepkimeye girmiş, çinkoyla girmemiştir.","Asit iki metalle de tepkimeye girmiştir.","Asit iki metalle de tepkimeye girmemiştir."],
[None,"Gözlem tam tersini gösterir; kabarcıklar çinkonun üzerindedir.",
 "Altın yüzük parlak ve değişmeden kalmıştır.",
 "Çinkonun üzerinde gaz kabarcıkları ve mat bir leke oluşmuştur."],
"Çizimde altın yüzük asit damlasından sonra parlak ve değişmeden kalmıştır; çinko parçasının üzerinde ise gaz kabarcıkları ve mat bir leke oluşmuştur. Asitler çinkoyla tepkimeye girer, altınla girmez. Kuyumcular bu farktan yararlanarak altının gerçek olup olmadığını anlayabilir.","P41")
# 42
q("model_benzetme","bağlam","orta",
"Bir öğretmen, asitlerin mermere etkisini anlatmak için bir benzetme yapıyor: \"Asit mermerle karşılaşınca, şekerin çayda erimesi gibi değil, köpüren bir tablet gibi davranır.\"\n\n**Öğretmenin bu benzetmeyle vurgulamak istediği nokta aşağıdakilerden hangisidir?**",
["Asidin mermere etkisi gaz çıkışıyla gerçekleşen kimyasal bir değişimdir.","Asit mermeri fiziksel olarak eritir.","Mermer asitte çözündükten sonra yeniden elde edilebilir.","Mermer asitte suda olduğundan daha az değişir."],
[None,"Öğretmen benzetmeyi tam da \"şekerin erimesi gibi değil\" diyerek kurmuştur.",
 "Tepkimede yeni maddeler (ör. karbon dioksit) oluştuğu için mermer basit yollarla geri elde edilemez.",
 "Mermer suda belirgin biçimde değişmez, asitte ise aşınır."],
"Şekerin çayda erimesi yeni madde oluşmayan bir çözünmedir. Köpüren tablet ise gaz çıkararak yeni maddeler oluşturur; asidin mermerle tepkimesinde de karbon dioksit gazı çıkar. Öğretmen bu karşılaştırmayla asidin mermere etkisinin kimyasal bir değişim olduğunu vurgular.")
# 43
CIZ["P73"]=tablo(["Kumaş","Kuvvetli asitte","Kuvvetli bazda"],[["Pamuklu","lifleri dağılır","değişmez"],["Yünlü","değişmez","lifleri çözülür"]],gen=(5.0,1.3))
q("siniflandirma","tablolu","zor",
"Bir iş güvenliği firması iki çalışana önlük hazırlıyor. Cemre akülere asit dolduruyor, Tufan ise fabrikanın yağlı kazanlarını kuvvetli bazik temizleyiciyle yıkıyor. Firma, iki kumaşı kısa süre asit ve baz çözeltisinde bekletip deniyor.\n\n**Deneme sonuçlarına göre çalışanlara hangi önlükler verilmelidir?**",
["Cemre'ye yünlü, Tufan'a pamuklu","Cemre'ye pamuklu, Tufan'a yünlü","İkisine de pamuklu","İkisine de yünlü"],
[None,"Yağlı işi asitle, akü işini bazla eşleştirir; akü sıvısı asittir, asit pamuklu kumaşı dağıtır.",
 "Yalnız baz sütununa bakar; Cemre'nin çalıştığı asit pamuklu kumaşın liflerini dağıtır.",
 "Yalnız asit sütununa bakar; Tufan'ın çalıştığı baz yünlü kumaşın liflerini çözer."],
"Cemre asitle çalışır; asitte değişmeyen kumaş yünlüdür. Tufan bazla çalışır; bazda değişmeyen kumaş pamukludur. Asit ve bazların maddelere etkisi maddenin cinsine göre değiştiği için iki çalışana aynı kumaş uygun değildir.","P73",kurgu="KG15",islev="Öğrenci kumaşların asit ve bazdaki değişimini yalnız görselden alır.")
# 44
GEM["P44"]=("""Two panels side by side. Panel 1 (left): a close-up of a single human tooth model, the enamel surface smooth and glossy, next to a glass of water. Panel 2 (right): the same tooth model after being kept in a glass of fizzy cola for a long time, the enamel surface dull, rough and slightly pitted; the glass of dark cola with bubbles stands next to it. No text, no numbers, no arrows.""",["Su","Kola"])
q("gunluk_yasam","görselli","kolay",
"Bir okul sağlık gününde diş hekimi, uzun süre suda ve kolada bekletilmiş iki diş modelini öğrencilere gösteriyor.\n\n**Diş hekiminin gösterdiği farkın nedeni aşağıdakilerden hangisidir?**",
["Koladaki asidin diş minesini aşındırması","Koladaki bazın diş minesini aşındırması","Koladaki şekerin dişin rengini değiştirmesi","Suyun diş minesini parlatması"],
[None,"Kola asidiktir; bazik değildir.",
 "Çizimdeki fark renkte değil, minenin pürüzlü ve çukurlu hâle gelmesindedir.",
 "Su mineyi parlatmaz; sudaki diş yalnızca değişmeden kalmıştır."],
"Çizimde kolada bekletilen dişin minesi matlaşmış, pürüzlü ve çukurlu hâle gelmiştir; sudaki diş ise değişmemiştir. Gazlı içecekler karbonik asit ve fosforik asit içerir; bu asitler diş minesini aşındırır. Su nötr olduğu için mineye bu etkiyi yapmaz.","P44")
# 45
q("olumsuz_kok","bağlam","zor",
"Kimya laboratuvarının güvenlik panosuna asit ve bazlarla çalışırken uyulacak kurallar yazılacak.\n\n**Aşağıdaki kurallardan hangisi asit ve bazların maddelere etkisiyle <u>gerekçelendirilemez</u>?**",
["Laboratuvarda koşmak yasaktır.","Asitler metal kaplarda saklanmaz.","Kuvvetli bazlarla çalışırken eldiven takılır.","Asit sıçrayan kumaş hemen bol suyla yıkanır."],
[None,"Asitler metallerle tepkimeye girerek onları aşındırdığı için bu kural asitlerin etkisiyle açıklanır.",
 "Bazlar cildin yağ ve protein yapısını çözdüğü için bu kural bazların etkisiyle açıklanır.",
 "Asitler kumaşı aşındırdığı için bu kural asitlerin etkisiyle açıklanır."],
"Asitlerin metal kaplarda saklanmaması, metallerle tepkimeye girmelerinden; eldiven takılması, bazların cilde etkisinden; kumaşın yıkanması, asitlerin kumaşı aşındırmasından kaynaklanır. Laboratuvarda koşmamak ise genel bir güvenlik kuralıdır; kaza ve yaralanmaları önler, ama asit ve bazların maddelere etkisiyle doğrudan ilgili değildir.")
# 46
CIZ["P74"]=tablo(["Atık","Asit çözeltisinde","Kuvvetli baz çözeltisinde"],[["1","kabarcık çıkar","değişmez"],["2","kabarcık çıkar","kabarcık çıkar"],["3","değişmez","çözülür"]],gen=(5.4,1.6))
q("deney_yorumlama","tablolu","zor",
"Geri dönüşüm tesisinde üç küçük atığın katılaşmış yağ, mermer ve alüminyum olduğu biliniyor ama hangisinin hangisi olduğu ayırt edilemiyor. Teknisyen Tülay Hanım atıklardan aldığı örnekleri iki çözeltide deniyor.\n\n**Tülay Hanım'ın deneme sonuçlarına göre atıklar hangi seçenekte doğru tanınmıştır?**",
["1: mermer, 2: alüminyum, 3: yağ","1: alüminyum, 2: mermer, 3: yağ","1: mermer, 2: yağ, 3: alüminyum","1: yağ, 2: alüminyum, 3: mermer"],
[None,"Metallerin yalnız asitle tepkimeye girdiğini sanır; alüminyum kuvvetli bazla da tepkimeye girer.",
 "Bazda çözülen maddeyi metal sanır; bazda çözülen yağdır, alüminyum ise asitte de kabarcık çıkarır.",
 "Yağı asitlerin çözdüğünü sanır; yağ asitte değişmez, mermer ise asitte kabarcık çıkarır."],
"Mermer kalsiyum karbonattır; asitte kabarcık çıkarır, bazda değişmez: 1. atık. Alüminyum hem asitle hem kuvvetli bazla tepkimeye girip gaz çıkarır: 2. atık. Yağ asitte değişmez, bazda çözülür: 3. atık.","P74",kurgu="KG6",islev="Öğrenci atıkların iki çözeltide verdiği sonuçları yalnız görselden alır.")
# 47
GEM["P47"]=("""Single panel: a school laboratory. A student has accidentally spilled a few drops of a clear liquid on the back of her hand; she is holding the hand under a running cold-water tap at the lab sink, while the teacher, wearing goggles, stands next to her pointing at the tap. On the bench behind, an open bottle with a corrosion hazard diamond icon (no letters). No text, no numbers.""",[])
q("karar_tasarim","görselli","orta",
"Deney sırasında Zerrin'in eline birkaç damla kuvvetli asit çözeltisi sıçrıyor.\n\n**Öğretmenin Zerrin'e yaptırdığı ilk müdahalenin gerekçesi aşağıdakilerden hangisidir?**",
["Asidi seyreltip ciltten uzaklaştırmak","Asidi kuvvetli bir bazla nötrleştirmek","Asidin cilde işlemesini hızlandırmak","Suyla asidin rengini değiştirmek"],
[None,"Cilde kuvvetli baz dökmek de yanığa neden olur; ilk müdahale bol suyla yıkamaktır.",
 "Su asidin etkisini hızlandırmaz, seyrelterek azaltır.",
 "Asit renksizdir; yıkamanın amacı renk değil, asidi uzaklaştırmaktır."],
"Çizimde öğretmen Zerrin'in elini akan suyun altında tutmasını sağlamaktadır. Asitler cildi aşındırdığı için asit en kısa sürede uzaklaştırılmalıdır; bol su hem asidi seyreltir hem de ciltten temizler. Kuvvetli bir bazla nötrleştirmeye çalışmak cilde ikinci bir zarar verebileceği için doğru bir ilk müdahale değildir.","P47",kurgu='KG17',islev='Öğrenci öğretmenin yaptırdığı müdahaleyi yalnız görselden alır.')
# 48
q("surec_siralama","öncüllü","orta",
"Taş oymacısı Rüstem Usta, kireç taşı levhada kabartma desen elde etmek için mumla kaplı yerlerin asitten etkilenmemesinden yararlanıyor. İşlemleri karışık olarak yazmıştır:\n\nK. Levha asitten çıkarılıp bol suyla yıkanır.\nL. Desenin olduğu yerler mumla kaplanır.\nM. Mum levhadan kazınarak temizlenir.\nN. Levha seyreltik asit çözeltisinde bir süre bekletilir.\n\n**Desenin kabartma olarak kalması için işlemler hangi sırayla yapılmalıdır?**",
["L, N, K, M","N, L, K, M","L, N, M, K","L, M, N, K"],
[None,"Mumu asitten sonra sürer; desen korunmadığı için bütün yüzey aşınır.",
 "Mumu levha yıkanmadan kazır; yüzeyde kalan asit bu kez deseni aşındırır.",
 "Mumu asitten önce kazır; desen korunmadan asitte kaldığı için kabartma oluşmaz."],
"Asit, kireç taşıyla tepkimeye girip onu aşındırır; mum bu teması önler. Önce desen mumla kaplanır (L), sonra levha asitte bekletilir ve yalnız mumsuz yerler aşınır (N). Levha yıkanarak asit uzaklaştırılır (K); ancak bundan sonra mum temizlenir (M). Böylece desen yüzeyden yüksekte kalır.",kurgu="KG17")
# 49
CIZ["P49"]=cizgiler([0,2,4,6,8,10],[[0,25,45,58,64,65]],[""],"Süre (dakika)","Toplanan gaz (mL)",ylim=(0,75),gen=(5,2.9))
q("grafik_yorumlama","grafikli","zor",
"Yaz okulundaki Sinem, bir miktar asit çözeltisine fazla miktarda mermer parçası bırakıyor ve çıkan karbon dioksit gazını topluyor (temsilî veriler). 8. dakikadan sonra gaz çıkışı neredeyse duruyor; mermer parçalarının bir kısmı hâlâ beherde duruyor.\n\n**Gaz çıkışının durmasının en olası nedeni aşağıdakilerden hangisidir?**",
["Beherdeki asit tepkimede tükenmiştir.","Beherdeki mermer tamamen tükenmiştir.","Mermer bazik bir maddeye dönüşmüştür.","Toplanan gaz tekrar mermere dönüşmüştür."],
[None,"Kökte mermer parçalarının bir kısmının hâlâ beherde durduğu belirtilmiştir.",
 "Mermerin bazik bir maddeye dönüşmesi gaz çıkışının durmasını açıklamaz; tepkime asitle mermer arasındadır.",
 "Çıkan gaz toplanmıştır; mermere geri dönmez."],
"Grafikte gaz miktarı ilk dakikalarda hızla artmış, 8. dakikadan sonra 64-65 mL'de sabitlenmiştir. Mermer fazla olduğu ve beherde hâlâ mermer bulunduğu için tepkimenin durmasının nedeni asidin tükenmesidir. Tepkimeye giren iki maddeden biri bittiğinde gaz çıkışı da durur.","P49")
# 50
q("hata_bulma","bağlam","kolay",
"Bisiklet zincirini onaran Tamer'in elleri yağlanıyor. Ellerini sabunlu suyla yıkayınca yağın çıktığını görüyor ve not alıyor: \"Sabun yağı çözdü. Yağları asitler çözdüğüne göre sabun asidiktir.\"\n\n**Tamer'in notundaki hata hangisidir?**",
["Yağları bazlar çözer; bu gözlem sabunun bazik olmasıyla açıklanır.",
 "Sabun yağı çözmez; yağ yalnız suyun etkisiyle çıkmıştır.",
 "Yağları nötr maddeler çözer; bu gözlem sabunun nötr olmasıyla açıklanır.",
 "Asitler yağları çözer ama sabun yağla değil deriyle tepkimeye girer."],
[None,"Gözlemi yok sayar; su yağı tek başına çıkarmaz, sabun etkili olmuştur.",
 "Sabunu nötr sanır; sabunlu su baziktir.",
 "Yanlış bilgiyi (asitler yağı çözer) doğru kabul eder; yağları çözen bazlardır."],
"Tamer'in gözlemi doğrudur: sabunlu su yağı çıkarmıştır. Hata, kullandığı bilgidedir; yağları asitler değil bazlar çözer. Sabun bazik özellik gösterdiği için yağı temizler.",kurgu="KG4")
# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""Single panel: laboratory materials neatly laid out on a white bench, seen from slightly above: six identical test tubes in a rack, a bottle of dilute acid with a corrosion hazard diamond icon (no letters), a 10 mL graduated cylinder, small strips of three different metals (silvery magnesium ribbon, grey zinc strip, reddish copper strip) cut to equal size, tweezers, a pair of goggles and gloves, a stopwatch with a blank face. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Kenan, çizimdeki malzemelerle \"Asitler bütün metallerle tepkimeye girer mi?\" sorusunu araştıracaktır.",
[("Bu araştırma sorusu için sınanabilir bir hipotez yazınız.","Asitler magnezyum ve çinko ile tepkimeye girerek gaz çıkarır, bakır ile tepkimeye girmez (ya da: Asitler bazı metallerle tepkimeye girer, bazılarıyla girmez).",2,
  "Hipotez yazılmış ama sınanabilir bir ilişki ya da tahmin içermiyorsa 1 puan."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: metalin türü. Bağımlı: gaz çıkışı (kabarcık oluşup oluşmaması ya da miktarı). Kontrol: asit çözeltisinin türü ve miktarı, şeritlerin büyüklüğü, süre.",3,
  "Üç değişken türünden ikisini doğru yazan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
 ("Deneyde alınması gereken iki güvenlik önlemini yazınız.","Gözlük ve eldiven takmak; asidi dereceli silindirle dikkatle ölçmek, tüpleri kendine ve arkadaşına doğrultmamak; çıkan gazı koklamamak, alev yaklaştırmamak (herhangi ikisi).",2,
  "Yalnız bir önlem yazan cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=beherler([dict(sivi="renksiz",cisim="şerit",cisim_renk="#cfd8dc",kab=16,et="1\nMagnezyum"),dict(sivi="renksiz",cisim="şerit",cisim_renk="#9e9e9e",kab=5,et="2\nDemir"),dict(sivi="renksiz",cisim="şerit",cisim_renk="#ffd54f",kab=0,et="3\nAltın")],baslik="Aynı asit çözeltisi",gen=(5.4,3.1))
o("deney_yorumlama","orta",
"Bir öğretmen aynı asit çözeltisinden eşit miktarda konan üç behere özdeş boyutta magnezyum, demir ve altın şeritler bırakıyor. Bir dakika sonraki görünüm çizimde verilmiştir.",
[("Hangi metaller asitle tepkimeye girmiştir? Çizimden gerekçe gösteriniz.","Magnezyum ve demir; şeritlerin çevresinde gaz kabarcıkları oluşmuştur. Altının çevresinde kabarcık yoktur.",2,
  "Metalleri doğru bulup gerekçe yazmayan cevap 1 puan."),
 ("Magnezyum ve demiri tepkime hızı bakımından karşılaştırınız.","Magnezyum demirden daha hızlı tepkimeye girmiştir; aynı sürede magnezyumun çevresinde daha çok kabarcık oluşmuştur.",2,
  "Karşılaştırmayı yapıp kabarcık sayısını gerekçe olarak kullanmayan cevap 1 puan."),
 ("Çıkan gazın adını yazınız ve bu gazı tanımak için bir yol öneriniz.","Hidrojen gazı. Gaz bir tüpte toplanıp ağzına yanan kıymık yaklaştırılırsa küçük bir patlama sesi duyulur (öğretmen gözetiminde).",3,
  "Gazın adını doğru yazıp tanıma yolunu yazmayan cevap 2 puan; yalnız tanıma yolunu doğru yazan cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=cizgiler([0,1,2,3,4],[[20,17.5,15.2,13.3,12],[20,19.2,18.5,17.9,17.4],[20,20,20,20,20]],["Limon suyunda","Sirkede","Saf suda"],"Süre (gün)","Mermerin kütlesi (g)",ylim=(10,21),gen=(5.2,3.0),xt=[0,1,2,3,4])
o("grafik_yorumlama","zor",
"Restorasyon atölyesinde özdeş üç mermer parçası limon suyu, sirke ve saf suda bekletiliyor; kütleleri her gün ölçülüyor (temsilî veriler).",
[("Dört günün sonunda her mermerin kaybettiği kütleyi grafikten hesaplayınız.","Limon suyunda 20 − 12 = 8 g; sirkede 20 − 17,4 = 2,6 g; saf suda 0 g.",2,
  "İki değeri doğru hesaplayan cevap 1 puan."),
 ("Saf sudaki mermerin deneydeki görevini yazınız.","Kontrol grubudur; asit olmayan ortamda mermerin aşınmadığını göstererek kütle kaybının asitten kaynaklandığını kanıtlar.",2,
  "\"Karşılaştırma için\" deyip neyi kanıtladığını yazmayan cevap 1 puan."),
 ("Limon suyunun sirkeden daha çok aşındırmasının olası nedenini yazınız ve bunu sınamak için bir ölçüm öneriniz.","Bu limon suyu kullanılan sirkeden daha asidik olabilir (pH değeri daha küçüktür). İki sıvının pH değerleri pH metreyle ölçülüp karşılaştırılabilir.",3,
  "Nedeni doğru yazıp ölçüm önermeyen cevap 2 puan; yalnız ölçüm öneren cevap 1 puan.")],"P53")
# O4
GEM["P54"]=("""Two panels side by side showing the same old stone building facade in a city with heavy traffic. Panel 1 (left): a photo-like flat illustration of a decorative marble relief on the facade as it looked long ago, with sharp, clear carved details. Panel 2 (right): the same relief today, with rounded, worn-away details, dark streaks running down and small holes in the stone; chimneys and traffic with exhaust in the background. No text, no numbers, no arrows.""",["Yıllar önce","Bugün"])
o("neden_sonuc","orta",
"Bir şehirdeki tarihî binanın mermer süslemelerinin yıllar içindeki değişimi çizimde gösterilmiştir.",
[("Süslemelerdeki aşınmanın kimyasal nedenini açıklayınız.","Mermer kalsiyum karbonat içerir; havadaki kirleticilerin oluşturduğu asidik yağmurlar mermerle tepkimeye girerek onu aşındırır.",3,
  "Asitlerin mermeri aşındırdığını yazıp asidin kaynağını belirtmeyen cevap 2 puan; yalnız \"yağmur aşındırmış\" diyen cevap 1 puan."),
 ("Bu tepkimede açığa çıkan gazın adını yazınız.","Karbon dioksit.",1,
  "Kısmi puan yoktur."),
 ("Mermer yüzeylerin temizliğinde kullanılmaması gereken bir ürün türünü gerekçesiyle yazınız.","Asidik temizleyiciler (ör. kireç sökücü, tuz ruhu); asitler mermerle tepkimeye girerek onu aşındırır.",3,
  "Ürün türünü doğru yazıp gerekçe vermeyen cevap 2 puan; yalnız \"sert temizleyiciler\" gibi belirsiz cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=renk_tablo(["Madde","Asit çözeltisinde","Baz çözeltisinde"],[["Mermer","gaz çıkışı","değişim yok"],["Tereyağı","değişim yok","çözülür"],["Alüminyum","gaz çıkışı","gaz çıkışı"],["Bakır","değişim yok","değişim yok"],["Saç teli","değişim yok","çözülür"]],ilk_gen=1.7,gen_h=2.0)
o("siniflandirma","orta",
"Bir öğretmen beş maddenin asit ve baz çözeltilerinde gösterdiği değişimleri tabloyla veriyor.",
[("Tablodaki maddelerden yalnız asitten, yalnız bazdan ve her ikisinden etkilenenleri ayrı ayrı yazınız.","Yalnız asitten: mermer. Yalnız bazdan: tereyağı, saç teli. Her ikisinden: alüminyum. Hiçbirinden: bakır.",3,
  "Gruplardan üçünü doğru veren cevap 2 puan; iki grubu doğru veren cevap 1 puan."),
 ("Lavabo açıcıların saç ve yağ tıkanıklığını açabilmesini tablodaki bir bilgiyle açıklayınız.","Lavabo açıcılar baziktir; tabloda bazın tereyağını ve saç telini çözdüğü görülür.",2,
  "Bazik olduğunu yazıp tablodan veri kullanmayan cevap 1 puan."),
 ("Kuvvetli bazik bir ürünün alüminyum kapta saklanmaması gerektiğini tablodan gerekçelendiriniz.","Tabloda alüminyum baz çözeltisinde gaz çıkararak tepkimeye girmiştir; kap aşınıp delinebilir.",2,
  "Tepkimeyi yazıp kabın zarar göreceğini belirtmeyen cevap 1 puan.")],"P55")
# O6
GEM["P56"]=("""Single panel: a household cleaning cupboard with doors open. On the shelves stand: a bottle of limescale remover with a corrosion hazard diamond icon, a bottle of drain opener with the same icon, a bottle of bleach, a spray bottle of degreaser, a box of baking soda, a bottle of vinegar. Below the shelves on the floor: an aluminium bucket, a plastic bucket and a glass jar. A pair of rubber gloves hangs on the door. No text, no numbers, no letters.""",[])
o("karar_tasarim","zor",
"Bir ev temizlik firmasının eğitmeni, çalışanlara dolaptaki ürünlerin doğru kullanımı ve saklanmasıyla ilgili bir eğitim veriyor. Dolabın üst rafında soldan sağa kireç sökücü, lavabo açıcı, çamaşır suyu, yağ çözücü, karbonat ve sirke; alt rafında alüminyum kova, plastik kova ve cam kavanoz vardır.",
[("Kireç sökücü ile lavabo açıcının saklanabileceği ve saklanamayacağı kapları dolabın altındakiler arasından seçiniz; gerekçelerini yazınız.","İkisi de plastik kovada ya da kendi plastik şişesinde saklanabilir. Kireç sökücü (asit) alüminyum kovada saklanamaz, çünkü asitler alüminyumla tepkimeye girer. Lavabo açıcı (kuvvetli baz) da alüminyum kovada saklanamaz, çünkü bazlar alüminyumla tepkimeye girer.",3,
  "İki ürün için alüminyumun uygun olmadığını yazıp gerekçeyi yalnız biri için açıklayan cevap 2 puan; yalnız bir ürün için doğru seçim yapan cevap 1 puan."),
 ("Mermer tezgâhtaki yağ lekesi için dolaptaki hangi ürün kullanılmalı, hangisi kullanılmamalıdır? Gerekçesiyle yazınız.","Yağ çözücü (bazik) kullanılabilir; bazlar yağı çözer ve mermerle tepkimeye girmez. Kireç sökücü ya da sirke (asidik) kullanılmamalıdır; asitler mermeri aşındırır.",2,
  "Kullanılacak ürünü doğru seçip kullanılmayacak ürünü belirtmeyen cevap 1 puan."),
 ("Çalışanların eldiven kullanmasını asit ve bazların maddelere etkisiyle açıklayınız.","Asitler cildi aşındırıp yakar; bazlar cildin yağ ve protein yapısını çözerek tahriş eder. Eldiven bu temasları önler.",2,
  "Yalnız asitlerin ya da yalnız bazların cilde etkisini açıklayan cevap 1 puan.")],"P56")
# O7
CIZ["P57"]=cubuklar(["Toz\nmermer","Küçük\nparçalar","Tek\nbüyük parça"],[60,40,15],"1 dakikada çıkan gaz (mL)",renk="#ffcc80",ylim=(0,70),gen=(4.6,2.8))
o("veri_yorumlama","zor",
"Mimarlık öğrencisi Uğur, eşit kütlede mermeri toz, küçük parçalar ve tek büyük parça hâlinde eşit miktardaki aynı asit çözeltisine koyuyor; 1 dakikada çıkan gazı ölçüyor (temsilî veriler).",
[("Grafikteki sonuçları karşılaştırınız ve bir genelleme yazınız.","Toz mermerden 60 mL, küçük parçalardan 40 mL, büyük parçadan 15 mL gaz çıkmıştır. Mermer ne kadar küçük parçalara ayrılırsa asitle tepkime o kadar hızlı olur.",3,
  "Karşılaştırmayı doğru yapıp genelleme yazmayan cevap 2 puan; yalnız genelleme yazan cevap 1 puan."),
 ("Bu sonucu asidin mermerle temas ettiği yüzeyle açıklayınız.","Toz hâlinde mermerin asitle temas eden yüzeyi en büyüktür; asit aynı anda daha çok mermerle tepkimeye girer.",2,
  "Yüzeyden söz edip temasın artmasını açıklamayan cevap 1 puan."),
 ("Tarihî eserlerde ince oymalı bölümlerin düz yüzeylerden daha hızlı aşınmasını bu deneyle ilişkilendiriniz.","İnce oymalı bölümlerde asidik yağmurun değdiği yüzey, mermerin kütlesine göre daha büyüktür; bu nedenle bu bölümler daha hızlı aşınır.",2,
  "İlişkiyi kurup yüzey kavramını kullanmayan cevap 1 puan.")],"P57")
# O8
CIZ["P58"]=tablo(["Öğrenci","Gözlem","Yorum"],[["Lütfi","sirkedeki çinkodan kabarcık çıktı","çıkan gaz karbon dioksittir"],["Meltem","sabunlu suda mermer değişmedi","bazlar mermeri aşındırmaz"],["Nuri","sirkedeki bakır değişmedi","sirke asidik değildir"],["Okan","lavabo açıcı saç telini çözdü","bazlar saçı çözer"]],gen=(6,2.1))
o("hata_bulma","orta",
"Bir laboratuvar dersinde dört öğrenci gözlemlerini ve yorumlarını tabloya yazıyor.",
[("Hangi öğrencilerin yorumları hatalıdır? Doğrusunu yazınız.","Lütfi: çinko ile asidin tepkimesinden çıkan gaz hidrojendir. Nuri: bakır asitle tepkimeye girmediği için değişmemiştir; bu, sirkenin asidik olmadığını göstermez.",3,
  "İki hatalı yorumu bulup yalnız birini düzelten cevap 2 puan; yalnız bir hatalı yorumu bulup düzelten cevap 1 puan."),
 ("Nuri'nin sirkenin asidik olup olmadığını sınamak için deneyinde yapması gereken değişikliği ve beklenen sonucu yazınız.","Bakır yerine magnezyum ya da çinko kullanmalı (kabarcık çıkışı gözlenir) ya da sirkeyi mavi turnusolle denemelidir (kâğıt kırmızıya döner).",2,
  "Geçerli bir değişiklik önerip beklenen sonucu yazmayan cevap 1 puan."),
 ("Okan'ın gözleminin hangi günlük hayat ürününün çalışma ilkesini açıkladığını yazınız.","Lavabo açıcının (bazik gider açıcının) saç tıkanıklığını açması.",2,
  "Ürünü doğru yazıp ilkeyi (bazın saçı çözmesi) belirtmeyen cevap 1 puan.")],"P58")
# O9
GEM["P59"]=("""Three panels side by side showing the same raw egg in a glass jar. Panel 1: egg with hard white shell in clear vinegar, many bubbles on the shell. Panel 2: after two days, the egg without shell, translucent and rubbery, slightly larger, the yolk visible inside through the membrane. Panel 3: the shell-less egg is gently placed in a jar of plain water next to a second shell-less egg in a jar of very salty water (salt crystals at the bottom); the one in plain water looks plump and swollen, the one in salty water looks shrunken and wrinkled. No text, no numbers, no arrows.""",["1","2","3"])
o("deney_yorumlama","orta",
"Bir fen kulübü \"çıplak yumurta\" deneyi yapıyor: yumurtaları sirkede bekletip kabuksuz hâle getiriyor ve sonra farklı sıvılara koyuyor.",
[("1. çizimde kabuk üzerinde oluşan kabarcıkların nedenini açıklayınız.","Yumurta kabuğu kalsiyum karbonat içerir; sirkedeki asetik asit kabukla tepkimeye girer ve karbon dioksit gazı çıkar.",2,
  "Asitle tepkimeyi yazıp gazın adını ya da kabuğun içeriğini belirtmeyen cevap 1 puan."),
 ("2. çizimdeki yumurtanın hangi bölümünün asitten etkilendiğini, hangi bölümünün etkilenmediğini açıklayınız.","Asit yalnız kalsiyum karbonatlı kabuğu çözmüş; kabuğun altındaki zar asitten etkilenmemiş ve yumurtayı bir arada tutmuştur.",2,
  "Zarın kaldığını yazıp asidin etkisinin kabukla sınırlı olduğunu belirtmeyen cevap 1 puan."),
 ("Kabuğu çözülen yumurtayı sirke yerine sabunlu suda bekletseydik kabuk çözülür müydü? Gerekçesiyle yazınız.","Çözülmezdi; sabunlu su baziktir ve yumurta kabuğunu (kalsiyum karbonatı) çözen asitlerdir.",3,
  "\"Çözülmezdi\" deyip sabunlu suyun bazik olduğunu belirtmeyen cevap 2 puan; yalnız \"sabun yumurtayı temizler\" gibi ilgisiz gerekçe yazan cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=sema(["Asit sıçradı","Bölgeyi\nbol suyla\nyıka","Öğretmene\nhaber ver","Kirlenen\nkıyafeti\nçıkar"],gen=(6,1.45),w=1.75,h=1.0,renk="#ffebee",kenar="#c62828")
o("surec_siralama","kolay",
"Bir laboratuvarın kapısına, asit sıçradığında yapılacakları gösteren bir akış şeması asılmıştır.",
[("Bölgeyi bol suyla yıkamanın amacını asitlerin etkisiyle açıklayınız.","Asitler cildi ve kumaşı aşındırır; bol su asidi seyreltip uzaklaştırarak etkisini azaltır.",2,
  "Yıkamanın amacını yazıp asitlerin cilde etkisini belirtmeyen cevap 1 puan."),
 ("Asit sıçrayan kıyafetin neden çıkarılması gerektiğini yazınız.","Kıyafete emilen asit kumaşı aşındırır ve cilde temas etmeyi sürdürerek yanığa neden olabilir.",2,
  "Kumaşın aşınmasını ya da ciltle temasın sürmesini tek başına yazan cevap 1 puan."),
 ("Aynı şemanın lavabo açıcı gibi kuvvetli bir baz sıçradığında da kullanılabileceğini bazların etkisiyle gerekçelendiriniz.","Kuvvetli bazlar da cildin yağ ve protein yapısını çözerek tahriş eder ve kumaşa zarar verir; bol suyla yıkamak bazı da seyreltip uzaklaştırır.",3,
  "Bazların cilde etkisini yazıp yıkamanın işe yarama nedenini belirtmeyen cevap 2 puan; yalnız \"aynı şekilde yapılır\" diyen cevap 1 puan.")],"P60")
# O11
o("hipotez_sinama","zor",
"Gözde, \"Bazlar metallerin hiçbiriyle tepkimeye girmez.\" hipotezini sınamak istiyor. Elinde sodyum hidroksit çözeltisi, magnezyum, alüminyum, bakır ve çinko şeritler, tüpler, gözlük ve eldiven var.",
[("Hipotezi sınamak için deney planı yazınız.","Dört tüpe eşit miktarda sodyum hidroksit çözeltisi konur; tüplere özdeş büyüklükte magnezyum, alüminyum, bakır ve çinko şeritler bırakılır; belirli bir süre gaz çıkışı gözlenip kaydedilir. Gözlük ve eldiven kullanılır.",3,
  "Farklı metallerin aynı baz çözeltisinde denendiği planı yazıp kontrol edilen değişkenleri ya da güvenliği belirtmeyen cevap 2 puan; yalnız \"metalleri baza atarım\" diyen cevap 1 puan."),
 ("Beklenen sonuçlara göre hipotez desteklenir mi, çürütülür mü? Açıklayınız.","Çürütülür; alüminyum ve çinko şeritlerin çevresinde gaz kabarcıkları oluşur, yani baz bu metallerle tepkimeye girer.",2,
  "\"Çürütülür\" deyip hangi metallerin tepkimeye girdiğini yazmayan cevap 1 puan."),
 ("Hipotezi çürütmek için en az kaç metalin tepkimeye girmesi gerektiğini gerekçesiyle yazınız.","Bir tanesi yeterlidir; \"hiçbiriyle\" diyen bir genellemeyi tek bir aykırı örnek çürütür.",2,
  "Doğru sayıyı gerekçesiz veren cevap 1 puan.")])
# O12
CIZ["P62"]=agac(["Asitler cam kaplarda saklanabilir.","Bazlar alüminyumla tepkimeye girmez.","Asitle yumurta kabuğunun tepkimesinde karbon dioksit çıkar."])
o("tanilayici_agac","orta",
"Dönem sonu tekrar etkinliğinde öğrenciler panodaki tanılayıcı dallanmış ağaçta ilerliyor.",
[("Bütün ifadeleri doğru değerlendiren öğrencinin ulaşacağı çıkışı yolu göstererek yazınız.","I: D, II: Y, III: D → 3. çıkış.",2,
  "D-Y değerlendirmesini doğru yapıp çıkışı yanlış okuyan cevap 1 puan."),
 ("1. çıkışa ulaşan öğrencinin hangi ifadeyi yanlış değerlendirdiğini yazınız ve doğrusunu açıklayınız.","II'yi yanlış değerlendirmiştir; bazlar alüminyumla tepkimeye girer, bu nedenle ifade yanlıştır.",2,
  "Yanlış değerlendirilen ifadeyi bulup açıklama yazmayan cevap 1 puan."),
 ("III numaralı ifadedeki gazı, asidin magnezyumla tepkimesinde çıkan gazla karşılaştırınız.","Yumurta kabuğu ile asidin tepkimesinde karbon dioksit, magnezyum ile asidin tepkimesinde hidrojen çıkar; iki gaz farklıdır.",2,
  "İki gazdan yalnız birini doğru adlandıran cevap 1 puan.")],"P62")
# O13
GEM["P63"]=("""Single panel: a farm storage shed. On a shelf stands a large metal (galvanised zinc-coated steel) canister whose bottom edge is corroded and leaking a few drops; next to it a farmer in gloves is pouring the same liquid into a large thick plastic jerrycan. On the canister a corrosion hazard diamond icon (no letters). No text, no numbers, no arrows.""",[])
o("gunluk_yasam","orta",
"Bir çiftçi, tarımda kullandığı asidik bir sıvıyı uzun süre çinko kaplı metal bir bidonda sakladığını ve bidonun dibinin delindiğini fark ediyor.",
[("Bidonun delinmesinin nedenini açıklayınız.","Bidonun çinko kaplaması ve metali asitle tepkimeye girmiş, aşınarak delinmiştir.",2,
  "Asit-metal tepkimesini yazıp aşınmayı belirtmeyen cevap 1 puan."),
 ("Çiftçinin sıvıyı plastik bidona aktarmasının gerekçesini yazınız.","Uygun plastik asitle tepkimeye girmez; sıvı güvenle saklanır.",2,
  "\"Plastik dayanıklıdır\" gibi kimyasal tepkimeden söz etmeyen cevap 1 puan."),
 ("Çiftçinin sıvıyı aktarırken alması gereken iki önlemi asitlerin etkisiyle gerekçelendiriniz.","Eldiven ve gözlük takmalı (asit cildi ve gözü yakar); uzun kollu kıyafet giymeli (asit kumaşı ve cildi aşındırır); sıçramayı önlemek için huni kullanmalı (herhangi ikisi, gerekçesiyle).",3,
  "İki önlemi yazıp yalnız birini gerekçelendiren cevap 2 puan; yalnız bir önlem yazan cevap 1 puan.")],"P63")
# O14
CIZ["P64"]=kartlar([("Pelin","\"Sabunun elimizi\nkaygan yapması,\nbazın cilde bir\netkisidir.\""),("Rıza","\"Asitler bütün\nmaddeleri\naşındırır.\""),("Sevda","\"Mermer heykeller\nasidik yağmurdan\nzarar görür.\"")],sutun=3,gen=(6,2.0),h=1.45,renk="#fff3e0",kenar="#e65100")
o("gorus_degerlendirme","orta",
"Fen dersinde üç öğrenci asit ve bazların maddelere etkisiyle ilgili görüşlerini kartlara yazıyor.",
[("Hangi öğrencilerin görüşleri doğrudur? Gerekçelendiriniz.","Pelin doğru: bazlar cildin yüzeyindeki yağ ve protein yapısını çözmeye başlar, kayganlık hissi bundandır. Sevda doğru: asitler mermerle tepkimeye girerek onu aşındırır.",3,
  "İki öğrenciyi bulup yalnız biri için gerekçe yazan cevap 2 puan; yalnız bir öğrenciyi gerekçesiyle veren cevap 1 puan."),
 ("Rıza'nın görüşünü iki karşı örnekle çürütünüz.","Altın, cam ve birçok plastik asitlerden etkilenmez; bakır da seyreltik asitlerle tepkimeye girmez (herhangi ikisi).",2,
  "Bir karşı örnek veren cevap 1 puan."),
 ("Rıza'nın görüşünü doğru bir ifadeye dönüştürünüz.","Asitler bazı metalleri (magnezyum, çinko, demir) ve mermer gibi kalsiyum karbonatlı maddeleri aşındırır; bazı maddeleri ise aşındırmaz.",2,
  "\"Asitler bazı maddeleri aşındırır\" deyip örnek vermeyen cevap 1 puan.")],"P64")
# O15 — deney tasarlatan
o("deney_tasarimi","zor",
"Bir diş macunu firması, gazlı içeceklerin diş minesine etkisini test etmek istiyor. Firmanın elinde diş minesiyle aynı maddeden yapılmış özdeş küçük tabletler, kola, su, hassas terazi ve özdeş bardaklar var.",
[("Bu deney için bir araştırma sorusu ve hipotez yazınız.","Soru: Kola, diş minesine benzeyen tabletleri aşındırır mı? Hipotez: Kolada bekletilen tabletler suda bekletilenlerden daha fazla kütle kaybeder.",2,
  "Yalnız soruyu ya da yalnız hipotezi doğru yazan cevap 1 puan."),
 ("Deneyin adımlarını yazınız; kontrol grubunu belirtiniz.","Tabletler tartılır; bir gruba eşit hacimde kola, diğerine su (kontrol grubu) konur; aynı süre (ör. 3 gün) bekletilir; tabletler çıkarılıp kurutulur ve yeniden tartılır; kütle kayıpları karşılaştırılır.",3,
  "Tartım-bekletme-tartım adımlarını yazıp kontrol grubunu belirtmeyen cevap 2 puan; yalnız \"kolaya koyup bakarım\" diyen cevap 1 puan."),
 ("Kolada bekletilen tabletlerin kütle kaybının nedenini açıklayınız.","Kola karbonik asit ve fosforik asit içerir; asitler mine benzeri tabletlerle tepkimeye girerek onları aşındırır.",2,
  "Kolanın asidik olduğunu yazıp aşındırma etkisini açıklamayan cevap 1 puan.")])

_harf_duzelt()
