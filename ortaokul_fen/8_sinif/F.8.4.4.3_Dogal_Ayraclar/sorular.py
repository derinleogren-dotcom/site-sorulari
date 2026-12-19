KOD="F.8.4.4.3"; AD="Günlük hayatta ulaşılabilecek malzemeleri asit-baz ayracı olarak kullanır."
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
CIZ["P01"]=tupler([dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="Limon\nsuyu"),dict(renk="mor",ust="mor",et="Şekerli\nsu"),dict(renk="yeşil",ust="yeşil",et="Sabunlu\nsu"),dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="Sirke"),dict(renk="yeşil",ust="yeşil",et="Karbonatlı\nsu")])
q("deney_yorumlama","görselli","kolay",
"Fen kulübündeki Arda, beş tüpe farklı sıvılar koyup her birine eşit miktarda kırmızı lahana suyu ekliyor ve oluşan renkleri not ediyor.\n\n**Arda'nın tüplerindeki renklere göre bazik özellik gösteren sıvılar hangileridir?**",
["Sabunlu su ve karbonatlı su","Limon suyu ve sirke","Şekerli su ve sabunlu su","Limon suyu ve karbonatlı su"],
[None,"Limon suyu ve sirkede lahana suyu pembe-kırmızı olmuştur; bu renk asidik ortamı gösterir.",
 "Şekerli suda renk mor kalmıştır; mor, nötr ortamın rengidir.",
 "Limon suyu pembe-kırmızı, karbonatlı su yeşildir; iki sıvı farklı gruptadır."],
"Kırmızı lahana suyu asidik ortamda pembe-kırmızı, nötr ortamda mor, bazik ortamda yeşil renk alır. Tüplerde yeşile dönen sıvılar sabunlu su ve karbonatlı sudur; bunlar baziktir. Şekerli sudaki mor renk, lahana suyunun kendi rengidir ve nötr ortamı gösterir; mor rengi bazik sanan öğrenci üçüncü seçeneğe yönelir.","P01")
# 2
GEM["P02"]=("""Four panels in a row, left to right, showing the steps of preparing red cabbage indicator in a home kitchen, hands only (no faces). Panel 1: a hand chopping a purple-red cabbage into small pieces on a wooden cutting board with a knife. Panel 2: the chopped purple cabbage pieces in a small steel pot of water on a stove, the water starting to turn deep purple, gentle steam. Panel 3: the purple liquid being poured from the pot through a kitchen strainer into a glass jug; the cabbage pieces stay in the strainer. Panel 4: the clear deep-purple liquid in a closed glass bottle standing on a shelf inside an open refrigerator. Panels equal size. No text, no numbers, no arrows.""",["1","2","3","4"])
q("surec_siralama","görselli","kolay",
"Bilim şenliğine hazırlanan Bahar, evde kırmızı lahanadan ayraç hazırlarken her adımın fotoğrafını çekip bir poster hazırlıyor.\n\n**Bahar'ın posterindeki 3. adımın amacı aşağıdakilerden hangisidir?**",
["Renkli sıvıyı lahana parçalarından ayırmak","Lahanadaki renkli maddenin suya geçmesini sağlamak","Ayracın bozulmasını geciktirmek","Lahanayı daha küçük parçalara ayırmak"],
[None,"Renkli maddenin suya geçmesi 2. adımda, kaynatma sırasında gerçekleşir.",
 "Ayracın bozulmasını geciktirmek 4. adımın, yani buzdolabında saklamanın amacıdır.",
 "Lahananın küçük parçalara ayrılması 1. adımda, doğrama sırasında yapılır."],
"Posterde 1. adımda lahana doğranır, 2. adımda suda kaynatılarak renkli maddesi suya geçirilir, 3. adımda sıvı süzgeçten geçirilir, 4. adımda şişede buzdolabına konur. Süzgeçten geçirme, ayraç olarak kullanılacak mor sıvıyı lahana parçalarından ayırır. İkinci seçenek kaynatma adımının amacını verir; adımları karıştıran öğrenci bu çeldiriciye yönelir.","P02")
# 3
CIZ["P03"]=renk_tablo(["Ayraç","Asidik ortam","Nötr ortam","Bazik ortam"],[["Kırmızı lahana suyu","renk:pembe-kırmızı","renk:mor","renk:yeşil"],["Zerdeçallı kâğıt","renk:sarı","renk:sarı","renk:kırmızı-kahve"],["Mavi turnusol","renk:kırmızı","renk:mavi","renk:mavi"]],ilk_gen=2.4,gen_h=1.55,fs=8.5)
q("karsilastirma","tablolu","orta",
"Bir fen öğretmeni, üç ayracın farklı ortamlarda aldığı renkleri tabloda veriyor ve öğrencilerden ayraçları karşılaştırmalarını istiyor.\n\n**Tablodaki bilgilere göre bir sıvının asidik, nötr ya da bazik olduğunu tek başına belirleyebilen ayraç hangisidir?**",
["Kırmızı lahana suyu","Zerdeçallı kâğıt","Mavi turnusol","Hiçbiri"],
[None,"Zerdeçallı kâğıt asidik ve nötr ortamda aynı renkte (sarı) kalır; bu ikisini ayıramaz.",
 "Mavi turnusol nötr ve bazik ortamda aynı renkte (mavi) kalır; bu ikisini ayıramaz.",
 "Lahana suyu üç ortamda üç farklı renk aldığı için tek başına yeterlidir."],
"Bir ayracın üç ortamı ayırt edebilmesi için her ortamda farklı renk alması gerekir. Tabloda yalnız kırmızı lahana suyu asidik ortamda pembe-kırmızı, nötr ortamda mor, bazik ortamda yeşil olur. Zerdeçallı kâğıt asidik ile nötrü, mavi turnusol nötr ile baziği ayıramaz; bu iki ayraç ancak birlikte kullanılırsa üç ortamı ayırt edebilir.","P03")
# 4
GEM["P04"]=("""Two panels side by side. Panel 1 (left): a white cotton T-shirt lying flat with a bright yellow curry/turmeric sauce stain on its front, a plate of yellow turmeric rice next to it. Panel 2 (right): the same T-shirt being scrubbed with a bar of soap over a sink; where the soap foam touches the stain, the stain has turned clearly red-brown, while the rest of the stain still looks yellow. No text, no numbers, no arrows.""",["1","2"])
q("neden_sonuc","görselli","orta",
"Yemekte tişörtüne zerdeçallı pilav döken Ceyda, lekeyi sabunla ovunca şaşırıyor ve annesine lekenin neden böyle göründüğünü soruyor.\n\n**Lekede gözlenen değişimin nedeni aşağıdakilerden hangisidir?**",
["Zerdeçal bir ayraçtır; bazik olan sabunla karşılaşınca rengi kırmızı-kahverengiye döner.","Zerdeçal asidik bir maddedir; sabun onu nötrleştirdiği için leke kırmızılaşır.","Sabun lekeyi çözmüş, kumaşın kendi rengi ortaya çıkmıştır.","Zerdeçal bir ayraçtır; asidik olan sabunla karşılaşınca rengi kırmızılaşır."],
[None,"Zerdeçal ayraç görevi yapar; renk değişimi nötrleşmeden değil, ayracın bazik ortamdaki renginden kaynaklanır.",
 "Kumaş beyazdır; ortaya çıkan kırmızı-kahverengi kumaşın rengi olamaz.",
 "Zerdeçalın renk değiştirdiği doğrudur, ama sabun asidik değil baziktir."],
"İlk çizimde leke sarı, ikinci çizimde sabun köpüğünün değdiği yerde kırmızı-kahverengidir. Zerdeçal doğal bir ayraçtır; asidik ve nötr ortamda sarı kalır, bazik ortamda kırmızı-kahverengiye döner. Sabun bazik olduğu için lekenin rengi değişmiştir; dördüncü seçenek ayracı doğru bilir ama sabunun asit-baz grubunu karıştırır.","P04")
# 5
q("deney_tasarimi","uzun şıklı","orta",
"Burak, \"Kırmızı lahana suyu bazik sıvılarda yeşil renk alır.\" hipotezini sınamak istiyor. Elinde lahana suyu, damlalık, özdeş bardaklar ve çeşitli sıvılar var.\n\n**Burak'ın hipotezini sınamak için yapacağı en uygun deney hangisidir?**",
["Sabunlu su, karbonatlı su ve kireç suyuna eşit miktarda lahana suyu ekleyip renkleri saf suya eklenen lahana suyunun rengiyle karşılaştırmak",
 "Limon suyu, sirke ve portakal suyuna eşit miktarda lahana suyu ekleyip renkleri karşılaştırmak",
 "Sabunlu suya farklı miktarlarda lahana suyu ekleyip rengin koyuluğunu karşılaştırmak",
 "Lahana suyunu farklı sürelerde kaynatıp oluşan renkleri karşılaştırmak"],
[None,"Bu sıvıların hepsi asidiktir; hipotez bazik sıvılar hakkında olduğu için onu sınamaz.",
 "Tek bir bazik sıvı ve değişen ayraç miktarı, \"bazik sıvılarda yeşil\" genellemesini sınamaz.",
 "Bu deney ayracın hazırlanışını inceler; bazik sıvılardaki rengi sınamaz."],
"Hipotez bazik sıvılarda oluşan rengi konu aldığı için birkaç farklı bazik sıvı denenmeli ve ayraç miktarı her bardakta eşit tutulmalıdır. Saf su bardağı nötr ortamdaki rengi (mor) göstererek karşılaştırma imkânı verir. Yalnız asidik sıvıları deneyen ikinci seçenek ayraç kullanımını doğru yapar ama hipotezle ilgisiz bir grubu inceler.")
# 6
CIZ["P06"]=kagitlar([dict(once="sarı",sonra="sarı",et="K"),dict(once="sarı",sonra="kırmızı-kahve",et="L"),dict(once="sarı",sonra="sarı",et="M"),dict(once="sarı",sonra="kırmızı-kahve",et="N")],gen=(5,2.9))
q("deney_yorumlama","görselli","kolay",
"Cansu, kendi hazırladığı zerdeçallı kâğıt şeritlerinin alt kısımlarını K, L, M ve N kaplarındaki sıvılara batırıp kurumaya bırakıyor.\n\n**Cansu'nun şeritlerine bakarak aşağıdakilerden hangisi kesin olarak söylenebilir?**",
["L ve N kaplarındaki sıvılar baziktir.","K ve M kaplarındaki sıvılar asidiktir.","K ve M kaplarındaki sıvılar nötrdür.","L ve N kaplarındaki sıvılar asidiktir."],
[None,"Zerdeçal asidik ortamda da nötr ortamda da sarı kalır; K ve M'nin asidik olduğu kesin değildir.",
 "Sarı kalan şerit, sıvının nötr olduğunu kesin göstermez; sıvı asidik de olabilir.",
 "Zerdeçal asidik ortamda kırmızılaşmaz, sarı kalır; kırmızı-kahverengi bazik ortamı gösterir."],
"Şeritlerde L ve N'nin batırılan kısmı kırmızı-kahverengiye dönmüş, K ve M sarı kalmıştır. Zerdeçal yalnız bazik ortamda kırmızı-kahverengi olur; bu nedenle L ve N'nin bazik olduğu kesindir. K ve M ise asidik ya da nötr olabilir; zerdeçal bu iki ortamı ayırt edemediği için ikinci ve üçüncü seçeneklerdeki yargılar kesin değildir.","P06")
# 7
q("gorus_degerlendirme","bağlam","orta",
"Ayraçlarla ilgili bir sınıf tartışmasında üç öğrenci şunları söylüyor:\nDeniz: \"Ayraçlar, ortamın asidik ya da bazik olduğunu renk değiştirerek gösteren maddelerdir.\"\nEgemen: \"Ayraçlar yalnızca laboratuvarda üretilebilir; evde ayraç hazırlanamaz.\"\nFulya: \"Turnusol kâğıdında kullanılan boya, likenlerden elde edilen doğal bir maddedir.\"\n\n**Hangi öğrencilerin söyledikleri doğrudur?**",
["Deniz ve Fulya","Yalnız Deniz","Deniz ve Egemen","Egemen ve Fulya"],
[None,"Fulya da haklıdır; turnusol boyası likenlerden elde edilir.",
 "Kırmızı lahana suyu ve zerdeçallı kâğıt evde hazırlanabilen ayraçlardır; Egemen yanılmaktadır.",
 "Egemen'in görüşü yanlış, Deniz'in görüşü ise doğrudur."],
"Deniz ayracın tanımını doğru vermiştir. Fulya da doğrudur: turnusol, likenlerden elde edilen doğal bir boya maddesidir. Egemen'in görüşü ise yanlıştır; kırmızı lahana suyu, zerdeçal, siyah çay gibi günlük hayattaki birçok malzeme evde ayraç olarak kullanılabilir.")
# 8
CIZ["P08"]=tupler([dict(renk="mor",ust="mor",et="Başlangıç"),dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="1. ekleme\nsonrası"),dict(renk="mor",ust="mor",et="2. ekleme\nsonrası"),dict(renk="yeşil",ust="yeşil",et="3. ekleme\nsonrası")],gen=(4.8,3.1))
q("deney_yorumlama","görselli","zor",
"Gökhan, içinde lahana suyu katılmış saf su bulunan bir tüpe sırayla üç farklı sıvıdan birkaç damla ekliyor. Her eklemeden sonra tüpün rengi değişiyor.\n\n**Gökhan'ın eklediği sıvılar sırasıyla aşağıdakilerden hangisi olabilir?**",
["Sirke — sabunlu su — sabunlu su","Sabunlu su — sirke — sirke","Sirke — saf su — sabunlu su","Sirke — sirke — sabunlu su"],
[None,"Sabunlu su eklenince renk yeşile dönerdi; ilk eklemedeki pembe-kırmızı renk asidik bir sıvıyı gösterir.",
 "Saf su eklemek ortamı asidik hâlden nötr hâle getirmez; renk pembe-kırmızı kalırdı.",
 "İkinci eklemede de sirke eklenseydi renk pembe-kırmızı kalır, mora dönmezdi."],
"Başlangıçta mor olan tüp ilk eklemeden sonra pembe-kırmızı olmuştur; eklenen sıvı asidiktir (sirke). İkinci eklemede renk mora dönmüştür; eklenen bazik sıvı asidin etkisini gidermiştir. Üçüncü eklemede renk yeşil olmuştur; bazik sıvı eklenmeye devam edilmiştir. Saf su eklemenin asidik ortamı nötre çevireceğini sanan öğrenci üçüncü seçeneğe yönelir.","P08")
# 9
GEM["P09"]=("""Two panels side by side, each showing a flowering hydrangea bush in a garden, same plant variety, same size. Panel 1 (left): the hydrangea flowers are clearly sky-blue. Panel 2 (right): the hydrangea flowers are clearly pink. Below each bush, a cut-away cross-section of the soil is visible. No text, no numbers, no arrows.""",["1. bahçe","2. bahçe"])
q("model_benzetme","görselli","zor",
"Bir peyzaj mimarı, iki bahçedeki aynı türden ortanca bitkilerini gösterip \"Ortanca, bahçede kendiliğinden çalışan bir ayraç gibidir.\" diyor. Bu tür ortanca asidik toprakta mavi, bazik toprakta pembe çiçek açar.\n\n**Mimarın benzetmesi ve çizimdeki bahçeler için aşağıdakilerden hangisi doğrudur?**",
["Ortanca, toprağın asitlik-bazlık durumuna göre farklı renk aldığı için ayraca benzetilmiştir; 1. bahçenin toprağı asidiktir.","Ortanca, toprağı asidik hâle getirdiği için ayraca benzetilmiştir; 2. bahçenin toprağı asidiktir.","Ortanca, her toprakta aynı renkte açtığı için ayraca benzetilmiştir; iki bahçenin toprağı nötrdür.","Ortanca, toprağın asitlik-bazlık durumuna göre farklı renk aldığı için ayraca benzetilmiştir; 1. bahçenin toprağı baziktir."],
[None,"Ayraç ortamı değiştirmez, ortamın durumunu gösterir; ayrıca pembe çiçek bazik toprağı gösterir.",
 "Çizimde iki bahçedeki çiçekler farklı renktedir; ayraç benzetmesi tam da bu farka dayanır.",
 "Benzetme doğru açıklanmış ama mavi çiçekli 1. bahçenin toprağı asidiktir."],
"Ayraçlar bulundukları ortamın asidik ya da bazik olmasına göre farklı renk alır; ortanca da toprağın durumuna göre farklı renkte çiçek açtığı için ayraca benzetilmiştir. Kökte verilen bilgiye göre bu ortanca asidik toprakta mavi açar; 1. bahçedeki mavi çiçekler toprağın asidik olduğunu gösterir. Benzetmenin sınırı da vardır: ortanca renk değişimini laboratuvar ayracı gibi hemen değil, büyürken gösterir.","P09")
# 10
q("oncullu","öncüllü","kolay",
"Bir öğrenci kırmızı lahana suyuyla ilgili bildiklerini defterine yazıyor:\n\nI. Lahana suyu, lahananın suda kaynatılıp süzülmesiyle hazırlanır.\nII. Lahana suyu saf suda mor renktedir.\nIII. Lahana suyu asidik sıvılarda yeşil renk alır.\n\n**Öğrencinin yazdıklarından hangileri doğrudur?**",
ONC,["II de doğrudur; lahana suyu nötr ortamda mor renktedir.",None,"III yanlıştır; asidik ortamda renk pembe-kırmızıdır.","I de doğrudur; III ise yanlıştır."],
"Lahana suyu, doğranan lahananın suda kaynatılıp süzülmesiyle hazırlanır (I). Saf su nötr olduğundan lahana suyu orada kendi rengi olan moru korur (II). Asidik sıvılarda lahana suyu yeşil değil pembe-kırmızı olur; yeşil renk bazik ortamın rengidir, bu yüzden III yanlıştır.",sira=True,dogru="I ve II")
# 11
CIZ["P11"]=cubuklar(["Pembe-\nkırmızı","Mor","Yeşil"],[7,2,3],"Madde sayısı",renk=["pembe-kırmızı","mor","yeşil"],ylim=(0,9),gen=(4.2,2.8),xl="Lahana suyunun aldığı renk")
q("veri_yorumlama","grafikli","kolay",
"Evdeki on iki maddeyi lahana suyuyla deneyen Hande, lahana suyunun her maddede aldığı rengi sayarak grafikte gösteriyor.\n\n**Hande'nin grafiğine göre denediği maddeler için aşağıdakilerden hangisi doğrudur?**",
["Asidik maddelerin sayısı, bazik ve nötr maddelerin toplamından fazladır.","Bazik maddelerin sayısı asidik maddelerin sayısından fazladır.","Nötr maddelerin sayısı bazik maddelerin sayısından fazladır.","Maddelerin yarısı baziktir."],
[None,"Yeşil renk alan (bazik) 3 madde, pembe-kırmızı renk alan (asidik) 7 maddeden azdır.",
 "Mor renk alan (nötr) madde sayısı 2, yeşil renk alan madde sayısı 3'tür.",
 "On iki maddenin yarısı 6'dır; bazik madde sayısı 3'tür."],
"Lahana suyu asidik maddelerde pembe-kırmızı, nötr maddelerde mor, bazik maddelerde yeşil olur. Grafikte 7 madde asidik, 2 madde nötr, 3 madde baziktir; 7 sayısı 2 + 3 = 5'ten büyüktür. Renk-grup eşleşmesini karıştıran öğrenci, yeşil sütunu asidik sanıp ikinci seçeneğe yönelebilir.","P11")
# 12
GEM["P12"]=("""Single panel: a dining table seen from slightly above. Two identical white bowls of shredded purple (red) cabbage salad side by side. In the left bowl the cabbage is its normal deep purple colour. In the right bowl a hand is squeezing a lemon half over the salad, and the cabbage pieces where the lemon juice has fallen have turned clearly bright pink-red, while some pieces at the edge are still purple. No text, no numbers, no arrows.""",["1","2"])
q("deney_yorumlama","görselli","kolay",
"Akşam yemeği için mor lahana salatası hazırlayan İlkay'ın babası, salatalardan birine limon sıkıyor. İlkay iki kâseyi karşılaştırıyor.\n\n**İlkay'ın gözlemine göre limon sıkılan salatadaki renk değişimini en iyi açıklayan ifade hangisidir?**",
["Lahanadaki renkli madde, limondaki asit nedeniyle pembe-kırmızıya dönmüştür.","Lahanadaki renkli madde, limondaki baz nedeniyle pembe-kırmızıya dönmüştür.","Limon suyu lahanayı pişirdiği için lahana pembe-kırmızıya dönmüştür.","Limon suyunun kendi rengi lahanaya geçmiştir."],
[None,"Limon bazik değil asidiktir; ayrıca bazik ortamda lahana yeşile döner.",
 "Limon suyu lahanayı pişirmez; renk değişimi asit-baz etkileşiminden kaynaklanır.",
 "Limon suyu açık sarımsıdır; lahanaya pembe-kırmızı renk veremez."],
"Çizimde limon suyunun değdiği lahana parçaları pembe-kırmızıya dönmüş, değmeyenler mor kalmıştır. Kırmızı lahanadaki renkli madde doğal bir ayraçtır; limondaki sitrik asit ortamı asidik yaptığı için renk pembe-kırmızı olur. Limon suyunun rengi sarımsı olduğundan dördüncü seçenekteki açıklama gözlemle uyuşmaz.","P12")
# 13
CIZ["P13"]=tablo(["Tüp","İçindeki sıvı","Eklenen lahana suyu (mL)","Gözlenen renk"],[["1","limon suyu","2","pembe-kırmızı"],["2","sabunlu su","5","yeşil"],["3","saf su","2","mor"],["4","sirke","10","pembe-kırmızı"]],gen=(5.8,2.0))
q("hata_bulma","tablolu","orta",
"Işıl, farklı sıvıların lahana suyuyla oluşturduğu renkleri karşılaştırmak için yaptığı deneyin sonuçlarını tabloya yazıyor. Öğretmeni sonuçların güvenilir olmadığını söylüyor.\n\n**Öğretmenin bu yorumu yapmasının nedeni aşağıdakilerden hangisidir?**",
["Tüplere eklenen lahana suyu miktarları eşit tutulmamıştır.","Deneyde saf su kullanılmıştır.","Tüplerde farklı sıvılar kullanılmıştır.","Gözlenen renkler tabloya yazılmıştır."],
[None,"Saf su nötr ortamın rengini göstererek karşılaştırma sağlar; kullanılması doğrudur.",
 "Sıvının türü deneyin bağımsız değişkenidir; farklı olması gerekir.",
 "Gözlemleri kaydetmek doğru bir bilimsel davranıştır."],
"Tabloda lahana suyu miktarları 2, 5, 2 ve 10 mL'dir; renk koyuluğunu etkileyebilecek bu değişken sabit tutulmamıştır. Deneyde değiştirilmesi gereken tek şey sıvının türüdür; ayraç miktarı her tüpte eşit olmalıdır. Saf suyun kullanılması bir hata değil, tersine nötr ortamı gösteren bir karşılaştırma tüpüdür.","P13")
# 14
q("varsayim","bağlam","zor",
"Jale, mor renkli lahana suyunu bir hafta boyunca ağzı açık bir bardakta, sıcak bir odada bekletiyor. Bir hafta sonra sıvının kötü koktuğunu ve renginin bulanık kahverengimsi olduğunu görüyor.\n\n**Jale bu sıvıyı ayraç olarak kullansaydı aşağıdakilerden hangisi olurdu?**",
["Sıvılarda oluşan renkler beklenenden farklı ve güvenilmez olurdu.","Asidik sıvılarda renk daha belirgin biçimde pembe olurdu.","Ayraç, asidik ve bazik sıvıları daha kesin ayırt ederdi.","Bozulma ayracın renk değişimini etkilemezdi."],
[None,"Bozulan ayracın renk değiştirme özelliği zayıflar; renkler daha belirgin olmaz.",
 "Bozulma ayracın güvenilirliğini artırmaz, azaltır.",
 "Sıvının renginin kahverengimsi olması renk değişimlerinin de etkileneceğini gösterir."],
"Doğal ayraçlar bitkisel maddeler içerdiği için açıkta ve sıcakta bekletilince bozulur; bu nedenle ağzı kapalı kapta ve buzdolabında saklanır. Jale'nin ayracının rengi mordan kahverengimsiye dönmüştür; bu sıvıyla gözlenecek renkler beklenen pembe-mor-yeşil renklerden farklı ve güvenilmez olur. Son seçenek ayracın kendisinin değiştiğini gözden kaçırır.")
# 15
CIZ["P15"]=renk_tablo(["Sıvı","Lahana suyu","Zerdeçal","Mavi turnusol"],[["X","renk:yeşil","renk:kırmızı-kahve","renk:mavi"],["Y","renk:pembe-kırmızı","renk:sarı","renk:kırmızı"],["Z","renk:mor","renk:sarı","renk:mavi"]],ilk_gen=1.0,gen_h=1.7)
q("siniflandirma","tablolu","kolay",
"Bir laboratuvar teknisyeni etiketi düşmüş X, Y ve Z şişelerindeki sıvıları üç ayraçla deneyip sonuçları tabloya işliyor. Şişelerde sirke, tuzlu su ve sabunlu su olduğu biliniyor.\n\n**Teknisyenin tablosuna göre şişelerdeki sıvılar hangi seçenekte doğru eşleştirilmiştir?**",
["X: sabunlu su, Y: sirke, Z: tuzlu su","X: sirke, Y: sabunlu su, Z: tuzlu su","X: tuzlu su, Y: sirke, Z: sabunlu su","X: sabunlu su, Y: tuzlu su, Z: sirke"],
[None,"X'te lahana suyu yeşil, zerdeçal kırmızı-kahve olmuştur; X baziktir, sirke olamaz.",
 "Z'de lahana suyu mor kalmıştır; Z nötrdür, sabunlu su olamaz.",
 "Y'de mavi turnusol kırmızıya dönmüştür; Y asidiktir, tuzlu su olamaz."],
"X'te lahana suyu yeşil, zerdeçal kırmızı-kahverengi olmuştur; X bazik olan sabunlu sudur. Y'de lahana suyu pembe-kırmızı olmuş, mavi turnusol kırmızıya dönmüştür; Y asidik olan sirkedir. Z'de lahana suyu mor kalmış, zerdeçal sarı ve turnusol mavi kalmıştır; Z nötr olan tuzlu sudur.","P15")
# 16
GEM["P16"]=("""Single panel: a kitchen table. Two identical clear tulip-shaped Turkish tea glasses with saucers, filled with the same dark red-brown tea, side by side. A hand squeezes a lemon half over the right glass; the tea in the right glass has turned clearly lighter, a pale orange-yellow colour, while the left glass keeps its dark red-brown colour. A small bowl containing a white powder (baking soda) and a teaspoon stands beside the left glass. No text, no numbers, no arrows.""",["1","2"])
q("hipotez_sinama","görselli","orta",
"Kahvaltıda Kaan, çaya limon sıkılınca renginin açıldığını görüyor ve \"Demli çay da bir ayraçtır.\" diye düşünüyor. Ablası, bunu sınamak için diğer bardağa da yandaki kâseden bir çay kaşığı kabartma tozu katmayı öneriyor.\n\n**Ablanın önerdiği deneyin sonucunda Kaan'ın görüşünü destekleyen gözlem ne olmalıdır?**",
["1. bardaktaki çayın rengi koyulaşmalı ya da farklı bir tona dönmelidir.","1. bardaktaki çayın rengi 2. bardaktaki gibi açılmalıdır.","1. bardaktaki çayın rengi hiç değişmemelidir.","1. bardaktaki çay limonlu çayla aynı tadı almalıdır."],
[None,"Asidik ve bazik ortamda aynı yönde değişim olursa renk farkı asit-baz ayrımı yapmaz; ayraç olma iddiasını desteklemez.",
 "Renk değişmezse çayın bazik ortamda gösterge olmadığı anlaşılır; görüş zayıflar.",
 "Tat bir ayraç ölçütü değildir; laboratuvar mantığında maddeler tadılmaz."],
"Bir maddenin ayraç sayılması için asidik ve bazik ortamlarda farklı renk alması gerekir. Çizimde limon sıkılan çay açık turuncuya dönmüştür; bazik kabartma tozu katılan çay ise rengini koyulaştırırsa ya da farklı bir tona dönerse çayın iki ortamı ayırt ettiği anlaşılır. İkinci seçenekteki gözlem iki ortamda aynı değişimi gösterdiği için ayraç olma iddiasını desteklemez.","P16")
# 17
q("olumsuz_kok","bağlam","kolay",
"Bir öğretmen, öğrencilerinden evde ayraç olarak kullanılabilecek malzemeleri listelemelerini istiyor.\n\n**Aşağıdakilerden hangisinin listede yer alması <u>uygun değildir</u>?**",
["Sofra tuzu","Kırmızı lahana","Zerdeçal","Siyah çay"],
[None,"Kırmızı lahana suyu asidik, nötr ve bazik ortamda farklı renk aldığı için ayraç olarak kullanılır.",
 "Zerdeçal bazik ortamda sarıdan kırmızı-kahverengiye döner; doğal bir ayraçtır.",
 "Demli çayın rengi asidik ortamda açılır; ayraç olarak kullanılabilir."],
"Ayraç, ortamın asidik ya da bazik olmasına göre renk değiştiren maddedir. Kırmızı lahana, zerdeçal ve siyah çay içerdikleri renkli maddeler sayesinde bu özelliği gösterir. Sofra tuzu ise renksiz ve nötr bir maddedir; asidik ya da bazik ortamda renk değiştirmediği için ayraç olarak kullanılamaz.")
# 18
CIZ["P18"]=sema(["Zerdeçal\ntozunu\nalkolde çöz","Filtre kâğıdını\nkarışıma\nbatır","Kâğıdı\nkurumaya\nbırak","Kâğıdı\nşeritlere\nkes"],gen=(6,1.45),w=1.75,h=1.0,renk="#fffde7",kenar="#f9a825")
q("surec_siralama","görselli","orta",
"Ece, internetteki bir tariften yararlanarak zerdeçallı ayraç kâğıdı hazırlıyor ve adımları akış şemasına döküyor.\n\n**Ece'nin hazırladığı kâğıtlarla ilgili aşağıdakilerden hangisi doğrudur?**",
["Kâğıtlar sarı renktedir ve bazik sıvılara batırılınca kırmızı-kahverengiye döner.","Kâğıtlar kırmızı renktedir ve asidik sıvılara batırılınca sarıya döner.","Kâğıtlar mor renktedir ve bazik sıvılara batırılınca yeşile döner.","Kâğıtlar sarı renktedir ve asidik sıvılara batırılınca kırmızıya döner."],
[None,"Zerdeçal tozu sarıdır; kâğıt da sarı olur ve asidik ortamda rengi değişmez.",
 "Mor renk ve yeşile dönüş kırmızı lahana suyunun özelliğidir.",
 "Zerdeçallı kâğıt asidik ortamda sarı kalır; renk değişimi bazik ortamda olur."],
"Şemada zerdeçal tozu alkolde çözülüp filtre kâğıdına emdirilmiş ve kâğıt kurutulmuştur; zerdeçal sarı olduğundan kâğıtlar da sarıdır. Zerdeçal asidik ve nötr ortamda sarı kalır, bazik ortamda kırmızı-kahverengiye döner. Dördüncü seçenek kâğıdın rengini doğru verir ama değişimin olduğu ortamı ters kurar.","P18")
# 19
CIZ["P19"]=kagitlar([dict(once="mavi",sonra="kırmızı",et="Sirke"),dict(once="kırmızı",sonra="mavi",et="Kireç\nsuyu"),dict(once="mavi",sonra="mavi",et="Şekerli\nsu"),dict(once="kırmızı",sonra="kırmızı",et="Şekerli\nsu")],gen=(5.2,3.1))
q("deney_yorumlama","görselli","kolay",
"Laboratuvarda Lale, mavi ve kırmızı turnusol kâğıtlarının alt kısımlarını farklı sıvılara batırıyor; şekerli suyu iki kâğıtla da deniyor.\n\n**Lale'nin kâğıtlarına bakarak turnusol kâğıtları için hangi genellemeye ulaşılabilir?**",
["Mavi turnusol asidik ortamda kırmızıya, kırmızı turnusol bazik ortamda maviye döner; nötr ortamda iki kâğıt da rengini korur.","Mavi turnusol bazik ortamda kırmızıya, kırmızı turnusol asidik ortamda maviye döner.","İki turnusol kâğıdı da nötr ortamda renk değiştirir.","Turnusol kâğıtları yalnızca asidik ortamda renk değiştirir."],
[None,"Renk değişimleri ters kurulmuştur; sirke asidik, kireç suyu baziktir.",
 "Şekerli suya batırılan iki kâğıt da rengini korumuştur.",
 "Kireç suyunda kırmızı turnusol maviye dönmüştür; bazik ortamda da renk değişir."],
"Sirkeye batırılan mavi kâğıt kırmızıya, kireç suyuna batırılan kırmızı kâğıt maviye dönmüştür; sirke asidik, kireç suyu baziktir. Nötr şekerli suya batırılan mavi ve kırmızı kâğıtlar ise renklerini korumuştur. Bu gözlemler birlikte ilk seçenekteki genellemeyi verir; son seçenek bazik ortamdaki değişimi gözden kaçırır.","P19")
# 20
q("karar_tasarim","uzun şıklı","orta",
"Kamp yapan bir grup, yanlarında getirdikleri etiketsiz bir şişedeki sıvının asidik mi bazik mi olduğunu öğrenmek istiyor. Kamp mutfağında kırmızı lahana, tencere, ocak, süzgeç, sirke ve sabun var.\n\n**Grubun izleyeceği en uygun yol aşağıdakilerden hangisidir?**",
["Lahanadan ayraç hazırlayıp şişedeki sıvıya eklemek, rengi sirkeli ve sabunlu suya eklenen ayracın rengiyle karşılaştırmak","Şişedeki sıvının tadına bakarak ekşi mi acı mı olduğunu anlamak","Şişedeki sıvıya sabun ekleyip köpürüp köpürmediğini gözlemek","Şişedeki sıvıyı kaynatıp kokusunun değişip değişmediğini gözlemek"],
[None,"Bilinmeyen bir sıvının tadına bakmak tehlikelidir; laboratuvar ve kamp kuralları buna izin vermez.",
 "Köpürme asit-baz durumunu güvenilir biçimde göstermez.",
 "Kaynatma ve koku değişimi asitlik-bazlık hakkında güvenilir bilgi vermez; üstelik tehlikeli buhar oluşabilir."],
"Mutfaktaki kırmızı lahana, tencere, ocak ve süzgeçle lahana suyu ayracı hazırlanabilir. Ayracın sirkede (asidik) ve sabunlu suda (bazik) aldığı renkler karşılaştırma ölçeği olarak kullanılır; bilinmeyen sıvının rengi bunlardan hangisine benziyorsa sıvı o gruptandır. Tadına bakmak hem güvenli değildir hem de bilimsel bir yöntem değildir.")
# 21
CIZ["P21"]=tupler([dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="K"),dict(renk="mor",ust="mor",et="L"),dict(renk="yeşil",ust="yeşil",et="M"),dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="N")],gen=(4.6,3.0))
q("oncullu","öncüllü","zor",
"Mehmet, K, L, M ve N tüplerindeki dört sıvıya eşit miktarda lahana suyu ekliyor ve tüplerin renklerini kaydediyor. Ardından şu çıkarımları yapıyor:\n\nI. M'deki sıvıya kırmızı turnusol kâğıdı batırılırsa kâğıt maviye döner.\nII. K ve N'deki sıvılar aynı gruptandır.\nIII. L'deki sıvıya zerdeçallı kâğıt batırılırsa kâğıt kırmızı-kahverengiye döner.\n\n**Mehmet'in çıkarımlarından hangileri doğrudur?**",
ONC,["II de doğrudur; K ve N'de aynı renk oluşmuştur.",None,"III yanlıştır; L nötrdür ve zerdeçal nötr ortamda sarı kalır.","I de doğrudur; III ise yanlıştır."],
"M'deki yeşil renk sıvının bazik olduğunu gösterir; bazik sıvı kırmızı turnusolü maviye çevirir (I doğru). K ve N'de lahana suyu pembe-kırmızı olmuştur; ikisi de asidiktir (II doğru). L'de renk mordur, sıvı nötrdür; zerdeçal nötr ortamda sarı kalır, kırmızı-kahverengiye dönmez (III yanlış).",sira=True,dogru="I ve II")
# 22
GEM["P22"]=("""Single panel: a garden flower bed in early summer with purple-violet petunia or pansy flowers. A child (normal proportions, school clothes) is crouching and collecting dark violet petals into a small glass jar. Next to the child on a garden table: a mortar and pestle with crushed violet petals and a little water turning purple, a small funnel with filter paper over a second jar containing purple liquid, and three small transparent cups. No text, no numbers, no arrows.""",[])
q("deney_tasarimi","görselli","zor",
"Nazlı, bahçedeki mor menekşe yapraklarının da lahana gibi ayraç olarak kullanılıp kullanılamayacağını araştırmak istiyor. Yaprakları ezip suyla karıştırarak süzüyor ve elde ettiği mor sıvıyı üç bardağa paylaştırıyor.\n\n**Nazlı'nın üç bardaktaki deneyi nasıl tamamlaması gerekir?**",
["Bardaklara eşit miktarda sirke, saf su ve sabunlu su ekleyip renkleri karşılaştırmalı","Üç bardağa da eşit miktarda sirke ekleyip renkleri karşılaştırmalı","Bardaklara farklı miktarlarda saf su ekleyip renk koyuluğunu karşılaştırmalı","Bardakları farklı sıcaklıklarda bekletip renkleri karşılaştırmalı"],
[None,"Yalnız asidik ortam denenirse ayracın bazik ve nötr ortamdaki davranışı anlaşılamaz.",
 "Saf su miktarını değiştirmek yalnız rengi açar; asit-baz ayrımı hakkında bilgi vermez.",
 "Sıcaklık deneyin araştırma sorusuyla ilgili değildir; ayraç olma özelliğini sınamaz."],
"Bir maddenin ayraç olup olmadığını anlamak için asidik, nötr ve bazik ortamlardaki renkleri karşılaştırılmalıdır. Çizimdeki üç bardağa eşit miktarda sirke (asidik), saf su (nötr) ve sabunlu su (bazik) eklenirse renkler farklılaştığında menekşe suyunun ayraç olduğu anlaşılır. İkinci seçenek tek bir ortam kullandığı için karşılaştırma yapılamaz.","P22")
# 23
q("dy_dizisi","öncüllü","orta",
"Doğal ayraçlarla ilgili aşağıdaki ifadeleri Onur doğru (D) ya da yanlış (Y) olarak değerlendiriyor:\n\n• Zerdeçal, sabunlu suda kırmızı-kahverengi renk alır.\n• Kırmızı lahana suyu nötr ortamda yeşil renktedir.\n• Doğal ayraçlar ağzı kapalı kapta ve serin yerde saklanmalıdır.\n• Turnusol kâğıdı bazik sıvılarda mavi rengini kırmızıya çevirir.\n\n**Onur'un ifadeleri doğru değerlendirdiği sıralama hangisidir?**",
["D, Y, D, Y","D, D, D, Y","Y, Y, D, D","D, Y, Y, Y"],
[None,"Lahana suyu nötr ortamda mordur; yeşil renk bazik ortamın rengidir.",
 "Zerdeçal bazik sabunlu suda kırmızı-kahverengiye döner; ilk ifade doğrudur.",
 "Doğal ayraçlar bitkisel kaynaklı olduğundan bozulabilir; serin yerde saklanması doğrudur."],
"Sabunlu su bazik olduğu için zerdeçal kırmızı-kahverengi olur (D). Kırmızı lahana suyu nötr ortamda mordur, yeşil değildir (Y). Doğal ayraçlar bozulabildiği için ağzı kapalı kapta ve serin yerde saklanır (D). Mavi turnusol bazik değil asidik sıvılarda kırmızıya döner (Y).")
# 24
CIZ["P24"]=tupler([dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="Bahçe\ntoprağı\nsüzüntüsü"),dict(renk="mor",ust="mor",et="Saf su"),dict(renk="yeşil",ust="yeşil",et="Tarla\ntoprağı\nsüzüntüsü")],gen=(4.2,3.3),ara=1.5)
q("gunluk_yasam","görselli","kolay",
"Bir ziraat öğrencisi, bahçe ve tarla topraklarını ayrı ayrı suyla karıştırıp süzüyor. Süzüntülere ve karşılaştırma için saf suya eşit miktarda kırmızı lahana suyu ekliyor.\n\n**Öğrencinin tüplerine göre aşağıdakilerden hangisi doğrudur?**",
["Bahçe toprağı asidik, tarla toprağı bazik özellik gösterir.","Bahçe toprağı bazik, tarla toprağı asidik özellik gösterir.","İki toprak da nötrdür; renk farkı topraktaki kirden kaynaklanır.","Saf su tüpü gereksizdir; topraklar hakkında bilgi vermez."],
[None,"Renk-grup eşleşmesi ters kurulmuştur; pembe-kırmızı asidik ortamı gösterir.",
 "Süzüntüler berrak olduğu ve saf sudaki mor renkten farklılaştığı için fark asitlik-bazlıktan kaynaklanır.",
 "Saf su tüpü nötr ortamın rengini (mor) göstererek karşılaştırma ölçütü sağlar."],
"Bahçe toprağı süzüntüsünde lahana suyu pembe-kırmızı, tarla toprağı süzüntüsünde yeşil olmuştur. Saf su tüpündeki mor renk nötr ortamı gösterir; bahçe toprağı asidik, tarla toprağı baziktir. Saf su tüpü bir kontrol tüpüdür; renklerin hangi yöne değiştiğini anlamamızı sağladığı için son seçenekteki yargı yanlıştır.","P24")
# 25
q("neden_sonuc","bağlam","zor",
"Pelin, aynı lahana suyunu iki bardağa paylaştırıyor. Birinci bardağı mutfakta güneş alan pencerenin önünde, ikincisini buzdolabında ağzı kapalı bir şişede bir hafta bekletiyor. Bir hafta sonra birinci bardaktaki sıvı soluk ve bulanık, ikinci şişedeki sıvı ise ilk günkü gibi mor görünüyor.\n\n**Pelin'in gözlemi aşağıdaki sonuçlardan hangisini destekler?**",
["Doğal ayraçlar sıcak ve ışıklı ortamda bozulabildiği için serin ve kapalı kapta saklanmalıdır.","Lahana suyu güneş ışığında daha iyi bir ayraç hâline gelir.","Lahana suyunun rengi yalnızca asidik maddelerle değişir.","Buzdolabında bekletilen lahana suyu baziktir."],
[None,"Güneşteki sıvının rengi solmuştur; ayracın özelliği iyileşmemiş, bozulmuştur.",
 "Deneyde asit ya da baz eklenmemiştir; renk değişimi bozulmayla ilgilidir.",
 "İkinci şişedeki sıvı morluğunu korumuştur; mor renk nötr ortamın rengidir, bazik değildir."],
"Pelin'in deneyinde ayraç ve miktar aynıdır; değişen, bekletme koşullarıdır. Sıcak ve ışıklı ortamdaki lahana suyu soluk ve bulanık hâle gelmiş, buzdolabındaki ise rengini korumuştur. Bu gözlem doğal ayraçların bozulabildiğini ve serin, kapalı kapta saklanması gerektiğini destekler.")
# 26
CIZ["P26"]=renk_tablo(["Sıvı","Lahana suyu rengi","Öğrencinin yorumu"],[["Portakal suyu","renk:pembe-kırmızı","asidik"],["Arap sabunlu su","renk:yeşil","bazik"],["Musluk suyu","renk:mor","bazik"],["Çamaşır sodası","renk:yeşil","bazik"]],ilk_gen=2.0,gen_h=1.9)
q("hata_bulma","tablolu","kolay",
"Rabia, dört sıvıyı lahana suyuyla deneyip gözlediği renkleri ve kendi yorumlarını tabloya yazıyor.\n\n**Rabia'nın tablosundaki yanlış yorum hangi sıvıya aittir?**",
["Musluk suyu","Portakal suyu","Arap sabunlu su","Çamaşır sodası"],
[None,"Portakal suyunda renk pembe-kırmızıdır; asidik yorumu doğrudur.",
 "Arap sabunlu suda renk yeşildir; bazik yorumu doğrudur.",
 "Çamaşır sodasında renk yeşildir; bazik yorumu doğrudur."],
"Lahana suyu asidik ortamda pembe-kırmızı, nötr ortamda mor, bazik ortamda yeşil olur. Tabloda musluk suyunda renk mor kalmıştır; bu, sıvının nötr olduğunu gösterir, oysa Rabia \"bazik\" yazmıştır. Diğer üç satırda renk ile yorum birbiriyle uyumludur.","P26")
# 27
GEM["P27"]=("""Single panel: a school science classroom. On a teacher's desk lie: a strip of blue test paper and a strip of red test paper on a small tray; next to them a piece of grey-green crusty lichen growing on a small piece of tree bark and rock (clearly visible, natural lichen texture). A girl student holds a magnifying glass over the lichen, looking closely. No text, no numbers, no arrows.""",[])
q("gunluk_yasam","görselli","kolay",
"Biyoloji öğretmeni Sinan Bey, laboratuvarda kullanılan turnusol kâğıtlarının yanına ağaç kabuğu üzerindeki likeni koyuyor ve öğrencilere bu ikisi arasındaki bağlantıyı soruyor.\n\n**Sinan Bey'in kurduğu bağlantı aşağıdakilerden hangisidir?**",
["Turnusol kâğıdındaki ayraç boyası likenlerden elde edilir.","Likenler asidik ortamda maviye dönen bir ayraçtır.","Turnusol kâğıdı likenleri öldürmek için kullanılır.","Likenler yalnızca bazik topraklarda yaşadığı için turnusol kâğıdı gibi davranır."],
[None,"Likenlerden elde edilen boya asidik ortamda kırmızı olur; maviye dönmez.",
 "Turnusol kâğıdı canlıları öldürmek için değil, ortamın asitlik-bazlık durumunu göstermek için kullanılır.",
 "Likenlerin yaşadığı toprak türü ile turnusolün ayraç olması arasında böyle bir ilişki yoktur."],
"Turnusol kâğıdında kullanılan boya, bazı liken türlerinden elde edilen doğal bir ayraçtır. Bu nedenle turnusol, laboratuvarda kullanılmasına rağmen kaynağı doğada bulunan bir ayraç örneğidir. İkinci seçenek ayracın renk değişimini ters verir; mavi turnusol asidik ortamda kırmızıya döner.","P27")
# 28
CIZ["P28"]=ciftcubuk(["Limon","Sirke","Saf su","Sabun","Kireç\nsuyu"],[1,1,0,0,0],[0,0,0,1,1],"Mavi turnusol\nkırmızıya döndü","Kırmızı turnusol\nmaviye döndü","Renk değişimi\n(1: var, 0: yok)",ylim=(0,1.6),gen=(5.4,3.0),yt=[0,1])
q("veri_yorumlama","grafikli","zor",
"Bir öğrenci, beş sıvıyı mavi ve kırmızı turnusol kâğıtlarıyla deniyor; renk değişimi olduğunda 1, olmadığında 0 yazarak sonuçlarını grafikte gösteriyor.\n\n**Grafikteki verilere göre aşağıdakilerden hangisi söylenebilir?**",
["Saf suda iki kâğıdın da rengi değişmediği için saf su nötrdür.","Limon ve sirke kırmızı turnusolü maviye çevirdiği için baziktir.","Sabun ve kireç suyu mavi turnusolü kırmızıya çevirdiği için asidiktir.","Beş sıvının hepsi en az bir kâğıdın rengini değiştirmiştir."],
[None,"Limon ve sirkede kırmızıya dönen mavi turnusoldür; bu sıvılar asidiktir.",
 "Sabun ve kireç suyunda maviye dönen kırmızı turnusoldür; bu sıvılar baziktir.",
 "Saf suda iki sütun da 0'dır; saf su hiçbir kâğıdın rengini değiştirmemiştir."],
"Grafikte limon ve sirkede mavi turnusol kırmızıya dönmüştür; bu sıvılar asidiktir. Sabun ve kireç suyunda kırmızı turnusol maviye dönmüştür; bunlar baziktir. Saf suda iki kâğıdın da renk değişimi 0'dır; iki kâğıdın da rengini koruması sıvının nötr olduğunu gösterir. İkinci ve üçüncü seçenekler grafiğin hangi sütununun hangi kâğıda ait olduğunu karıştırır.","P28")
# 29
q("karsilastirma","uzun şıklı","zor",
"Bir öğretmen, \"Kırmızı lahana suyu ile zerdeçallı kâğıdı karşılaştırınız.\" diyor. Öğrencilerden gelen cevaplardan biri tam doğrudur.\n\n**Tam doğru olan karşılaştırma hangisidir?**",
["İkisi de evde hazırlanabilir; lahana suyu asidik, nötr ve bazik ortamı ayırt ederken zerdeçal yalnız bazik ortamı ayırt eder.","İkisi de evde hazırlanabilir; zerdeçal üç ortamı ayırt ederken lahana suyu yalnız asidik ortamı ayırt eder.","Lahana suyu doğal, zerdeçal yapay bir ayraçtır; ikisi de üç ortamı ayırt eder.","İkisi de yalnız laboratuvarda hazırlanabilir; ikisi de bazik ortamda yeşile döner."],
[None,"Ayırt etme yetenekleri ters verilmiştir; zerdeçal asidik ve nötr ortamda aynı renktedir.",
 "Zerdeçal da bitkisel, doğal bir ayraçtır ve üç ortamı ayırt edemez.",
 "İkisi de evde hazırlanabilir; bazik ortamda lahana suyu yeşil, zerdeçal kırmızı-kahverengi olur."],
"Kırmızı lahana ve zerdeçal mutfakta bulunan bitkisel malzemelerdir; ikisinden de evde ayraç hazırlanabilir. Lahana suyu asidik ortamda pembe-kırmızı, nötr ortamda mor, bazik ortamda yeşil olduğu için üç ortamı ayırt eder. Zerdeçal ise asidik ve nötr ortamda sarı kaldığı için yalnız bazik ortamı (kırmızı-kahverengi) ayırt edebilir.")
# 30
GEM["P30"]=("""Three panels side by side, each showing the same clear glass of dark purple-black grape juice (from black grapes) on a white table, with a small dropper above it. Panel 1: the juice in the glass is its original deep dark purple. Panel 2: after drops from a cut lemon are added, the juice has turned clearly bright red. Panel 3: after a spoon of white baking soda dissolved in water is added, the juice has turned clearly dark greenish-blue. Next to panel 2 lies a cut lemon; next to panel 3 a small box of white baking soda. No text, no numbers, no arrows.""",["Başlangıç","Limon eklendi","Karbonat eklendi"])
q("deney_yorumlama","görselli","zor",
"Kara üzüm suyunun ayraç özelliğini merak eden Selim, bir bardak üzüm suyuna önce limon, ayrı bir bardaktakine de karbonatlı su ekliyor.\n\n**Selim'in gözlemlerinden aşağıdaki sonuçlardan hangisi çıkarılabilir?**",
["Kara üzüm suyu asidik ve bazik ortamda farklı renk aldığı için ayraç olarak kullanılabilir.","Kara üzüm suyu yalnız asidik ortamda renk değiştirdiği için ayraç olarak kullanılamaz.","Kara üzüm suyu bazik ortamda kırmızı, asidik ortamda yeşilimsi mavi olur.","Kara üzüm suyunun rengi eklenen maddelerin kendi renginden kaynaklanır."],
[None,"Çizimde karbonat eklenen bardakta da renk değişmiştir.",
 "Renkler ters verilmiştir; limon (asidik) eklenince kırmızı, karbonat (bazik) eklenince yeşilimsi mavi olmuştur.",
 "Limon suyu ve karbonatlı su kırmızı ya da yeşilimsi mavi değildir; renk üzüm suyundaki boyadan gelir."],
"Çizimde kara üzüm suyu limon eklenince parlak kırmızıya, karbonat eklenince yeşilimsi maviye dönmüştür. Limon asidik, karbonat bazik olduğu için üzüm suyu iki ortamda farklı renk almıştır; bu, onun ayraç olarak kullanılabileceğini gösterir. Kara üzümdeki renkli madde kırmızı lahanadakine benzer bir bitki boyasıdır.","P30")
# 31
CIZ["P31"]=agac(["Zerdeçal asidik ortamda kırmızı-kahverengi olur.","Kırmızı lahana suyu bazik ortamda yeşil olur.","Turnusol boyası likenlerden elde edilir."])
q("tanilayici_agac","görselli","zor",
"Tolga, ayraçlarla ilgili tanılayıcı dallanmış ağaç etkinliğinde ifadeleri I'den başlayarak değerlendiriyor. Tolga yalnızca bir ifadeyi yanlış değerlendiriyor ve 1. çıkışa ulaşıyor.\n\n**Tolga'nın yanlış değerlendirdiği ifade hangisidir?**",
["I","II","III","I ve III"],
[None,"Yalnız II yanlış değerlendirilseydi yol Y-Y-D olur ve 7. çıkışa ulaşılırdı.",
 "Yalnız III yanlış değerlendirilseydi yol Y-D-Y olur ve 6. çıkışa ulaşılırdı.",
 "Soruda tek bir ifadenin yanlış değerlendirildiği belirtilmiştir; ayrıca D-D-Y yolu 2. çıkışa gider."],
"I yanlıştır (zerdeçal asidik ortamda sarı kalır), II doğrudur (lahana suyu bazik ortamda yeşildir), III doğrudur (turnusol boyası likenlerden elde edilir). Doğru yol Y-D-D'dir ve 5. çıkışa götürür. 1. çıkış D-D-D yoludur; doğru yoldan tek farkı I'in değerlendirilmesidir, yani Tolga I'i yanlış değerlendirmiştir.","P31",sira=True,dogru="I")
# 32
q("karar_tasarim","bağlam","kolay",
"Bir aşçı, mor lahana turşusunun rengini daha canlı pembe yapmak istiyor. Elinde sirke, karbonat ve tuz var.\n\n**Aşçının turşu suyuna hangisini eklemesi uygundur?**",
["Sirke","Karbonat","Tuz","Karbonat ve tuz"],
[None,"Karbonat bazik olduğu için lahananın rengini yeşile doğru çevirir.",
 "Tuz nötrdür; lahananın rengini pembeye çevirmez.",
 "İki madde de pembe rengi sağlamaz; karbonat rengi yeşile kaydırır."],
"Kırmızı lahanadaki renkli madde asidik ortamda pembe-kırmızı renk alır. Sirke asetik asit içerdiği için turşu suyunu asidik yapar ve lahananın rengini canlı pembeye çevirir. Karbonat bazik olduğundan rengi yeşile doğru kaydırır; tuz ise nötr olduğu için renk üzerinde belirgin bir etki yapmaz.")
# 33
CIZ["P33"]=tupler([dict(renk="sarı",ust="sarı",et="1"),dict(renk="sarı",ust="sarı",et="2"),dict(renk="kırmızı-kahve",ust="kırmızı-\nkahve",et="3")],baslik="Zerdeçal çözeltisi eklendikten sonra",gen=(3.6,3.2),ara=1.3)
q("varsayim","görselli","zor",
"Bir öğrenci 1, 2 ve 3 numaralı tüplerdeki sirke, tuzlu su ve sabunlu suya zerdeçal çözeltisi ekliyor; ama tüplerin hangisinde hangi sıvı olduğunu yazmayı unutuyor.\n\n**Öğrenci zerdeçal yerine kırmızı lahana suyu kullansaydı aşağıdakilerden hangisini yapabilirdi?**",
["1 ve 2 numaralı tüplerdeki sıvıları da birbirinden ayırt edebilirdi.","Yalnız 3 numaralı tüpteki sıvıyı belirleyebilirdi.","Hiçbir tüpteki sıvıyı belirleyemezdi.","1 ve 2 numaralı tüplerin ikisinin de asidik olduğunu görürdü."],
[None,"3 numaralı tüpü zerdeçalla zaten belirleyebiliyordu; lahana suyu daha fazlasını sağlar.",
 "Lahana suyu üç ortamda farklı renk aldığı için üç tüpü de belirleyebilirdi.",
 "Tüplerden biri tuzlu sudur ve nötrdür; ikisi birden asidik olamaz."],
"Zerdeçal 3 numaralı tüpte kırmızı-kahverengi olmuştur; bu tüpte bazik sabunlu su vardır. 1 ve 2'de zerdeçal sarı kalmıştır; zerdeçal asidik sirke ile nötr tuzlu suyu ayırt edemez. Kırmızı lahana suyu kullanılsaydı sirkede pembe-kırmızı, tuzlu suda mor renk oluşur ve 1 ile 2 de birbirinden ayırt edilirdi.","P33")
# 34
q("olumsuz_kok","uzun şıklı","orta",
"Bir fen kitabında doğal ayraçlarla ilgili bilgiler veriliyor.\n\n**Aşağıdaki ifadelerden hangisi doğal ayraçlar için <u>yanlıştır</u>?**",
["Doğal ayraçlar maddeleri asit ya da baza dönüştürerek renk değişimine neden olur.","Doğal ayraçlar bitkilerdeki renkli maddelerden elde edilebilir.","Doğal ayraçlar ortamın asitlik ya da bazlık durumuna göre renk değiştirir.","Bazı doğal ayraçlar asidik ve nötr ortamı birbirinden ayırt edemez."],
[None,"Kırmızı lahana, zerdeçal, kara üzüm gibi bitkilerin renkli maddeleri ayraç olarak kullanılır.",
 "Ayraçların temel özelliği budur.",
 "Zerdeçal asidik ve nötr ortamda sarı kaldığı için bu ifade doğrudur."],
"Ayraçlar maddenin asitlik-bazlık durumunu değiştirmez; yalnızca bu durumu renk değişimiyle gösterir. Bir sıvıya lahana suyu eklemek onu asidik ya da bazik yapmaz, sıvının zaten var olan özelliğini görünür kılar. Diğer seçenekler doğal ayraçlar için doğru bilgiler içerir.")
# 35
CIZ["P35"]=renk_tablo(["Ortam","Lahana suyu","Zerdeçal"],[["Kuvvetli asidik","renk:kırmızı","renk:sarı"],["Zayıf asidik","renk:pembe","renk:sarı"],["Nötr","renk:mor","renk:sarı"],["Zayıf bazik","renk:mavi-yeşil","renk:açık kahve"],["Kuvvetli bazik","renk:sarı-yeşil","renk:kırmızı-kahve"]],ilk_gen=2.1,gen_h=1.8)
q("veri_yorumlama","tablolu","zor",
"Bir kimya öğretmeni, kırmızı lahana suyu ve zerdeçalın farklı ortamlarda aldığı ayrıntılı renkleri tabloyla veriyor. Bir öğrenci bilinmeyen bir sıvıyı iki ayraçla deniyor: lahana suyu pembe, zerdeçal sarı oluyor.\n\n**Öğretmenin tablosuna göre bilinmeyen sıvı için aşağıdakilerden hangisi söylenebilir?**",
["Zayıf asidik bir sıvıdır; örneğin portakal suyu olabilir.","Kuvvetli bazik bir sıvıdır; örneğin lavabo açıcı olabilir.","Nötr bir sıvıdır; örneğin saf su olabilir.","Zayıf bazik bir sıvıdır; örneğin sabunlu su olabilir."],
[None,"Kuvvetli bazik ortamda lahana suyu sarı-yeşil, zerdeçal kırmızı-kahverengi olur.",
 "Nötr ortamda lahana suyu mor olur; pembe değildir.",
 "Zayıf bazik ortamda lahana suyu mavi-yeşil, zerdeçal açık kahverengi olur."],
"Tabloda lahana suyunun pembe olduğu tek ortam zayıf asidik ortamdır; zerdeçalın sarı kalması da bu ortamla uyumludur. Portakal suyu gibi hafif ekşi sıvılar zayıf asidiktir. Yalnız zerdeçala bakılsaydı sıvının asidik mi nötr mü olduğu ayırt edilemezdi; lahana suyunun pembe rengi kesin bilgiyi verir.","P35")
# 36
GEM["P36"]=("""Single panel: a science classroom. A teacher holds up a tall glass cylinder containing a clear purple liquid; she is pouring a small amount of a colourless liquid from a beaker into it, and at the top of the cylinder where the liquids meet the colour has turned bright pink, while the lower part is still purple. Three students watch: one is writing in a notebook, one points at the pink layer, one raises her hand. No text, no numbers, no arrows.""",[])
q("gorus_degerlendirme","görselli","orta",
"Öğretmen, mor renkli lahana suyunun bulunduğu silindire renksiz bir sıvı döküyor. Öğrenciler gördüklerini yorumluyor:\nUmay: \"Eklenen sıvı asidiktir.\"\nVolkan: \"Silindirin alt kısmındaki sıvı henüz eklenen sıvıyla karışmamıştır.\"\nYasemin: \"Eklenen sıvı renksiz olduğu için ayraç rengi değiştiremez; pembe renk yanılsamadır.\"\n\n**Hangi öğrencilerin yorumları gözlemle uyumludur?**",
["Umay ve Volkan","Yalnız Umay","Volkan ve Yasemin","Umay ve Yasemin"],
[None,"Volkan'ın yorumu da doğrudur; alt kısımdaki mor renk karışmanın henüz olmadığını gösterir.",
 "Yasemin'in yorumu yanlıştır; renksiz sıvılar da ayracın rengini değiştirebilir.",
 "Yasemin yanılmaktadır; renk değişimi gerçek bir kimyasal gözlemdir."],
"Çizimde sıvıların karıştığı üst kısım pembeye dönmüş, alt kısım mor kalmıştır. Lahana suyu asidik ortamda pembe-kırmızı olduğundan eklenen sıvı asidiktir (Umay); alttaki mor kısım, sıvının henüz oraya karışmadığını gösterir (Volkan). Yasemin'in görüşü yanlıştır: sirke gibi renksiz bir sıvı da ayracın rengini değiştirebilir, çünkü değişimi sıvının rengi değil asitliği belirler.","P36")
# 37
q("hipotez_sinama","bağlam","zor",
"Zafer, \"Mor renkli bütün bitki sularının rengi asidik ortamda değişir.\" hipotezini kuruyor. Mor lahana, kara üzüm ve böğürtlen sularına limon eklediğinde üçünün de renginin kırmızıya döndüğünü görüyor ve hipotezinin kanıtlandığını söylüyor.\n\n**Zafer'in vardığı sonuçla ilgili aşağıdakilerden hangisi doğrudur?**",
["Üç örnek hipotezi destekler ama kanıtlamaz; mor renkli bütün bitkiler denenmemiştir.","Üç örnek yeterlidir; hipotez kesin olarak kanıtlanmıştır.","Limon kullanıldığı için deney geçersizdir; sirke kullanılmalıydı.","Hipotez çürütülmüştür; çünkü renk mordan kırmızıya dönmüştür."],
[None,"Sınırlı sayıda örnek bir genellemeyi kesin olarak kanıtlamaz; tek bir aykırı örnek onu çürütebilir.",
 "Limon da asidiktir; asidik ortam oluşturmak için uygun bir maddedir.",
 "Renk değişimi hipotezin öngördüğü sonuçtur; hipotezi destekler."],
"Zafer'in denediği üç bitki suyunda da renk asidik ortamda değişmiştir; bu sonuçlar hipotezle uyumludur. Ancak hipotez \"mor renkli bütün bitki suları\" hakkındadır; üç örnek bu genellemeyi destekler, ama kesin olarak kanıtlamaz. Bilimde genellemeler çok sayıda gözlemle güçlenir; tek bir aykırı örnek ise onu çürütmeye yeter.")
# 38
CIZ["P38"]=tupler([dict(renk="sarı",ust="sarı",et="K"),dict(renk="kırmızı-kahve",ust="kırmızı-\nkahve",et="L"),dict(renk="sarı",ust="sarı",et="M")],baslik="Zerdeçal çözeltisi",gen=(5.6,3.0),ara=1.2)
q("deney_yorumlama","görselli","orta",
"Aynı sıvılar iki ayrı tüp takımına konuyor: Birinci takıma zerdeçal çözeltisi, ikinci takıma kırmızı lahana suyu ekleniyor. Zerdeçal takımının sonuçları çizimdedir; lahana suyu takımında ise K tüpü pembe-kırmızı, M tüpü mor oluyor.\n\n**K, L ve M tüplerindeki sıvılar sırasıyla hangi seçenekte doğru verilmiştir?**",
["Asidik — bazik — nötr","Nötr — bazik — asidik","Asidik — asidik — nötr","Bazik — asidik — nötr"],
[None,"Lahana suyu K'de pembe-kırmızı, M'de mor olmuştur; K asidik, M nötrdür.",
 "L'de zerdeçal kırmızı-kahverengiye dönmüştür; L baziktir.",
 "K'de zerdeçal sarı kalmıştır; K bazik olamaz."],
"Zerdeçal L tüpünde kırmızı-kahverengiye dönmüştür; L baziktir. K ve M'de zerdeçal sarı kalmıştır, yani bu sıvılar asidik ya da nötrdür. Lahana suyunun K'de pembe-kırmızı, M'de mor olması K'nin asidik, M'nin nötr olduğunu gösterir; iki ayracın bilgileri birleştirilerek sonuca ulaşılır.","P38")
# 39
GEM["P39"]=("""Single panel: a market stall in Türkiye selling dried spices in open sacks and bowls; in the front centre, a large bowl of bright yellow turmeric powder; next to it a bowl of red paprika flakes, a bowl of black pepper and a bowl of dried mint. A customer (adult) holds a small paper bag. The seller stands behind the stall. No text, no numbers, no letters on signs.""",[])
q("gunluk_yasam","görselli","kolay",
"Baharatçıdan sarı renkli zerdeçal tozu alan Ümit, bu tozla okulda ayraç kâğıdı hazırlayacak. Ümit'in amacı evdeki temizlik ürünlerinden hangilerinin bazik olduğunu bulmak.\n\n**Ümit, kâğıtta hangi gözlemi yaptığı ürünleri bazik olarak sınıflandırmalıdır?**",
["Sarıdan kırmızı-kahverengiye dönenleri","Sarı rengini koruyanları","Sarıdan yeşile dönenleri","Sarıdan pembeye dönenleri"],
[None,"Sarı rengini koruyan ürünler asidik ya da nötr olabilir; bazik değildir.",
 "Yeşil renk kırmızı lahana suyunun bazik ortamdaki rengidir; zerdeçalınki değildir.",
 "Pembe renk kırmızı lahana suyunun asidik ortamdaki rengidir."],
"Çizimdeki sarı zerdeçal tozuyla hazırlanan kâğıt da sarıdır. Zerdeçal bazik ortamda kırmızı-kahverengiye döner; asidik ve nötr ortamda sarı kalır. Ümit'in kâğıdını kırmızı-kahverengiye çeviren ürünler baziktir; yeşil ve pembe renkler başka bir ayraca, kırmızı lahanaya aittir.","P39")
# 40
q("deney_tasarimi","bağlam","kolay",
"Vildan, farklı sıvılara kırmızı lahana suyu ekleyerek renk değişimlerini karşılaştıracak.\n\n**Vildan'ın deneyinin güvenilir olması için her tüpte aynı tutması gereken değişken hangisidir?**",
["Eklenen lahana suyu miktarı","Tüpteki sıvının türü","Gözlenen renk","Sıvının asidik ya da bazik olması"],
[None,"Sıvının türü deneyde değiştirilen (bağımsız) değişkendir.",
 "Gözlenen renk deneyin sonucudur (bağımlı değişken).",
 "Sıvının asitlik-bazlık durumu, deneyle öğrenilmek istenen özelliktir."],
"Bu deneyde değiştirilen değişken sıvının türü, gözlenen değişken ise lahana suyunun aldığı renktir. Renk koyuluğu eklenen ayraç miktarından da etkilenebileceği için her tüpe eşit miktarda lahana suyu eklenmelidir. Böylece renk farkları yalnızca sıvıların özelliğine bağlanabilir.")
# 41
CIZ["P41"]=cizgiler([0,5,10,15,20],[[0,1,3,5,5]],[""],"Zerdeçallı kâğıda damlatılan\nsabunlu su (damla)","Kâğıttaki kırmızı-kahve\nlekenin çapı (mm)",ylim=(0,6),gen=(5,3))
q("veri_yorumlama","grafikli","orta",
"Bir öğrenci, zerdeçallı kâğıtların ortasına farklı sayıda sabunlu su damlası damlatıyor ve kâğıtta oluşan kırmızı-kahverengi lekenin çapını ölçerek grafik çiziyor (temsilî veriler).\n\n**Öğrencinin grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
["Damla sayısı 15'e kadar arttıkça leke büyümüş, sonra değişmemiştir.","Damla sayısı arttıkça leke sürekli küçülmüştür.","Sabunlu su asidik olduğu için kâğıtta leke oluşmuştur.","Hiç damlatılmayan kâğıtta da 1 mm'lik leke oluşmuştur."],
[None,"Grafik artan bir eğilim gösterir; leke küçülmemiştir.",
 "Zerdeçal asidik ortamda sarı kalır; kırmızı-kahverengi leke sabunlu suyun bazik olduğunu gösterir.",
 "Grafikte 0 damlada leke çapı 0 mm'dir."],
"Grafikte damla sayısı 0'dan 15'e çıkarken leke çapı 0'dan 5 mm'ye çıkmış, 20 damlada da 5 mm kalmıştır. Kırmızı-kahverengi leke zerdeçalın bazik ortamdaki rengidir; sabunlu suyun bazik olduğunu gösterir. Lekenin bir noktadan sonra büyümemesi, kâğıdın belli bir alanının ıslandıktan sonra fazladan damlaların leke çapını değiştirmediğini düşündürür.","P41")
# 42
q("model_benzetme","bağlam","kolay",
"Öğretmen, ayraçları anlatmak için bir benzetme yapıyor: \"Ayraçlar, trafik ışığı gibidir; ortamda ne olduğunu renkle haber verir.\"\n\n**Bu benzetmenin ayraçlar için anlatmaya çalıştığı özellik hangisidir?**",
["Ayraçların, ortamın asitlik-bazlık durumunu renk değişimiyle göstermesi","Ayraçların, ortamı asidik ya da bazik hâle getirmesi","Ayraçların, her ortamda aynı rengi göstermesi","Ayraçların, ışık yayarak çalışması"],
[None,"Trafik ışığı trafiği oluşturmaz, durumu bildirir; ayraç da ortamı değiştirmez.",
 "Trafik ışığı farklı durumlarda farklı renk gösterir; benzetme tam da bu farka dayanır.",
 "Benzetme ayraçların ışık yaydığını değil, renkle bilgi verdiğini anlatır."],
"Trafik ışığı yoldaki durumu renkle sürücüye bildirir; ayraç da ortamın asidik, nötr ya da bazik olduğunu renk değişimiyle gösterir. Benzetmenin sınırı vardır: ayraçlar ışık yaymaz ve ortamı yönetmez. İkinci seçenek ayraçların ortamı değiştirdiği yanılgısına dayanır.")
# 43
CIZ["P43"]=kagitlar([dict(once="mavi",sonra="kırmızı",et="X"),dict(once="kırmızı",sonra="kırmızı",et="X"),dict(once="mavi",sonra="mavi",et="Y"),dict(once="kırmızı",sonra="mavi",et="Y")],gen=(5.2,2.9))
q("siniflandirma","görselli","kolay",
"Bir eczacı, iki şişedeki X ve Y sıvılarını mavi ve kırmızı turnusol kâğıtlarıyla deniyor. Şişelerden birinde mide ilacı süspansiyonu, diğerinde C vitamini tabletinin çözeltisi var.\n\n**Eczacının kâğıtlarına göre X ve Y sıvıları hangi seçenekte doğru eşleştirilmiştir?**",
["X: C vitamini çözeltisi — Y: mide ilacı","X: mide ilacı — Y: C vitamini çözeltisi","X: C vitamini çözeltisi — Y: C vitamini çözeltisi","X: mide ilacı — Y: mide ilacı"],
[None,"X mavi turnusolü kırmızıya çevirmiştir; asidiktir. Mide ilacı baziktir.",
 "İki sıvı farklı kâğıtlarda farklı değişime yol açmıştır; aynı sıvı olamaz.",
 "X ile Y'nin kâğıtlardaki etkileri birbirinin tersidir; ikisi de mide ilacı olamaz."],
"X'e batırılan mavi kâğıt kırmızıya dönmüş, kırmızı kâğıt değişmemiştir; X asidiktir. Y'ye batırılan kırmızı kâğıt maviye dönmüş, mavi kâğıt değişmemiştir; Y baziktir. C vitamini (askorbik asit) asidik, mide ilacı ise baziktir; bu nedenle X C vitamini çözeltisi, Y mide ilacıdır.","P43")
# 44
GEM["P44"]=("""Two panels side by side. Panel 1 (left): a girl washing a dish in a kitchen sink, the dish has yellow turmeric-curry sauce residue; she uses green dish soap, and where the foamy soap touches the yellow residue it has become red-brown. Panel 2 (right): the same girl rinsing the dish under running tap water and squeezing a lemon half over the red-brown spot; the spot has turned back to yellow. No text, no numbers, no arrows.""",["1","2"])
q("neden_sonuc","görselli","zor",
"Bulaşık yıkayan Yaprak, zerdeçallı yemeğin bulaştığı tabakta önce bir renk değişimi, ardından limon sıkınca ikinci bir değişim gözlüyor.\n\n**Yaprak'ın 2. çizimde gözlediği değişimin nedeni aşağıdakilerden hangisidir?**",
["Limon asidik olduğu için bazik sabunun etkisini gidermiş ve zerdeçal yeniden sarıya dönmüştür.","Limon bazik olduğu için zerdeçalın rengini kırmızı-kahverengiye çevirmiştir.","Akan su lekeyi tamamen temizlemiştir; geriye tabağın sarı rengi kalmıştır.","Limonun sarı rengi lekenin üzerini kapatmıştır."],
[None,"Limon asidiktir; ayrıca 2. çizimde leke kırmızı-kahverengiden sarıya dönmüştür.",
 "Leke kaybolmamış, yalnız rengi değişmiştir; tabak sarı değil beyazdır.",
 "Limon suyunun rengi açık sarımsıdır; lekeyi bu kadar belirgin sarıya boyamaz."],
"1. çizimde bazik bulaşık sabunu zerdeçallı lekeyi kırmızı-kahverengiye çevirmiştir. 2. çizimde lekeye asidik limon sıkılınca bazik ortam ortadan kalkmış ve zerdeçal asidik-nötr ortamdaki rengine, sarıya dönmüştür. Bu gözlem, ayraçlardaki renk değişiminin geri dönebildiğini de gösterir.","P44")
# 45
q("oncullu","öncüllü","orta",
"Bir öğrenci, kırmızı lahana suyunu ayraç olarak kullanırken uyulması gereken kuralları listeliyor:\n\nI. Denenen sıvıların tadına bakılmaz.\nII. Her tüpe aynı miktarda lahana suyu eklenir.\nIII. Lahana suyu tüplere aynı damlalıkla, damlalık yıkanmadan sırayla eklenir.\n\n**Öğrencinin listesindeki kurallardan hangileri doğru bir deney için uygundur?**",
ONC,["II de uygundur; ayraç miktarı sabit tutulmalıdır.",None,"III uygun değildir; yıkanmayan damlalık sıvıları birbirine bulaştırır.","I de uygundur; III ise uygun değildir."],
"Laboratuvarda hiçbir sıvının tadına bakılmaz (I). Ayraç miktarı her tüpte eşit tutulmalıdır ki renk farkları yalnızca sıvılara bağlansın (II). Damlalık yıkanmadan kullanılırsa bir sıvının kalıntısı diğerine geçer ve renkler yanıltıcı olur; bu nedenle III uygun değildir.",sira=True,dogru="I ve II")
# 46
CIZ["P46"]=renk_tablo(["Bitki","Saf suda","Sirkede","Sabunlu suda"],[["Mor lahana","renk:mor","renk:pembe-kırmızı","renk:yeşil"],["Kırmızı gül","renk:pembe","renk:kırmızı","renk:yeşil"],["Ispanak","renk:koyu yeşil","renk:koyu yeşil","renk:koyu yeşil"],["Kara havuç","renk:mor","renk:kırmızı","renk:mavi-yeşil"]],ilk_gen=1.9,gen_h=1.55)
q("karsilastirma","tablolu","orta",
"Bir botanik kulübü, dört bitkiden elde ettiği suların saf su, sirke ve sabunlu sudaki renklerini tabloya kaydediyor.\n\n**Kulübün tablosuna göre hangi bitkinin suyu ayraç olarak kullanılamaz?**",
["Ispanak","Mor lahana","Kırmızı gül","Kara havuç"],
[None,"Mor lahana suyu üç ortamda üç farklı renk almıştır; iyi bir ayraçtır.",
 "Gül suyu sirkede kırmızı, sabunlu suda yeşil olmuştur; ortamları ayırt eder.",
 "Kara havuç suyu sirkede kırmızı, sabunlu suda mavi-yeşil olmuştur; ayraç olarak kullanılabilir."],
"Ayraç olarak kullanılabilen bir bitki suyunun asidik ve bazik ortamda farklı renk alması gerekir. Tabloda ıspanak suyu saf suda, sirkede ve sabunlu suda hep koyu yeşil kalmıştır; ortamı ayırt etmediği için ayraç olamaz. Bitkinin renkli olması tek başına yeterli değildir; önemli olan rengin ortama göre değişmesidir.","P46")
# 47
GEM["P47"]=("""Single panel: a school lab bench. Five identical small clear plastic cups in a row, each half filled with a liquid that has already been mixed with red cabbage indicator: cup 1 bright pink-red, cup 2 pink, cup 3 purple, cup 4 blue-green, cup 5 green-yellow. Behind the cups, a student's hand holds a dropper. Next to the cups lie a cut lemon, a bottle of vinegar, a glass of water, a bar of soap and a jar of drain-opener granules with a corrosion hazard diamond icon (no letters), but they are not in front of any particular cup (their order is mixed). No text, no numbers, no letters.""",["1","2","3","4","5"])
q("siniflandirma","görselli","zor",
"Kimya kulübünde Zeki, beş sıvıya lahana suyu ekleyerek oluşan renkleri sıralıyor. Öğretmeni, lahana suyunun kuvvetli asitte kırmızı, zayıf asitte pembe, nötrde mor, zayıf bazda mavi-yeşil, kuvvetli bazda sarı-yeşil olduğunu hatırlatıyor.\n\n**Zeki'nin bardaklarından hangisinde lavabo açıcı gibi kuvvetli bir baz bulunması beklenir?**",
["5","4","3","1"],
[None,"4. bardaktaki mavi-yeşil renk zayıf bazik ortamı gösterir; sabunlu su gibi bir sıvı olabilir.",
 "3. bardaktaki mor renk nötr ortamı gösterir.",
 "1. bardaktaki parlak pembe-kırmızı renk kuvvetli asidik ortamı gösterir."],
"Öğretmenin verdiği bilgiye göre kuvvetli bazik ortamda lahana suyu sarı-yeşil olur; çizimde bu renk 5. bardaktadır. 4. bardaktaki mavi-yeşil renk zayıf bazik bir sıvıyı, 1. bardaktaki pembe-kırmızı renk kuvvetli asidik bir sıvıyı gösterir. Lahana suyunun renk ölçeği sıvıların yalnız grubunu değil, kabaca ne kadar asidik ya da bazik olduklarını da gösterebilir.","P47")
# 48
q("hata_bulma","bağlam","zor",
"Oya, raporuna şu sonucu yazıyor: \"Zerdeçallı kâğıdı limon suyuna batırdım ve kâğıt sarı kaldı. Bu nedenle limon suyu nötr bir sıvıdır.\"\n\n**Oya'nın çıkarımındaki hata aşağıdakilerden hangisidir?**",
["Zerdeçal asidik ortamda da sarı kaldığı için bu gözlemle sıvının nötr olduğu söylenemez.","Zerdeçal asidik ortamda kırmızı-kahverengi olacağı için gözlem yanlış yapılmıştır.","Limon suyu bazik olduğu için kâğıdın kırmızı-kahverengi olması gerekirdi.","Zerdeçallı kâğıt yalnızca katı maddelerle kullanılabilir."],
[None,"Zerdeçal asidik ortamda renk değiştirmez; gözlem doğrudur.",
 "Limon suyu asidiktir; bazik değildir.",
 "Zerdeçallı kâğıt sıvılarla da kullanılır; batırma yöntemi doğrudur."],
"Oya'nın gözlemi doğrudur: zerdeçal limon suyunda sarı kalır. Hata çıkarımdadır; zerdeçal asidik ve nötr ortamda aynı rengi (sarı) gösterdiği için bu gözlem sıvının nötr mü asidik mi olduğunu belirlemeye yetmez. Oya limon suyunu kırmızı lahana suyu ya da mavi turnusolle de denemeliydi.")
# 49
CIZ["P49"]=sema(["Sıvıya\nlahana suyu\nekle","Renk\nmor mu?","Renk\npembe-kırmızı\nmı?","Sonucu\nkaydet"],gen=(6,1.45),w=1.75,h=1.0,renk="#ede7f6",kenar="#5e35b1")
q("surec_siralama","görselli","orta",
"Bir öğrenci, bilinmeyen sıvıları sınıflandırmak için bir akış şeması hazırlıyor. Şemada \"Renk mor mu?\" sorusuna \"Hayır\", \"Renk pembe-kırmızı mı?\" sorusuna da \"Hayır\" cevabı verilen bir sıvı var.\n\n**Öğrencinin şemasına göre bu sıvı hakkında hangi sonuç kaydedilmelidir?**",
["Bazik","Asidik","Nötr","Sınıflandırılamaz"],
[None,"Renk pembe-kırmızı olmadığına göre sıvı asidik değildir.",
 "Renk mor olmadığına göre sıvı nötr değildir.",
 "Lahana suyu üç ortamı da ayırt ettiği için üçüncü olasılık kesin sonuç verir."],
"Şemada lahana suyunun rengi önce mor olup olmadığına (nötr), sonra pembe-kırmızı olup olmadığına (asidik) göre sorgulanır. İki soruya da \"Hayır\" cevabı verildiyse renk yeşildir ve sıvı baziktir. Lahana suyu üç ortamda üç farklı renk aldığı için iki olasılığın elenmesi kalan tek olasılığı kesinleştirir.","P49")
# 50
q("varsayim","uzun şıklı","orta",
"Bir öğrenci, mavi turnusol kâğıdını önce sirkeye batırıp kırmızıya çeviriyor. Sonra kâğıdı iyice kurutuyor.\n\n**Öğrenci kurumuş bu kâğıdı sabunlu suya batırsaydı ne gözlenmesi beklenirdi?**",
["Kâğıdın rengi kırmızıdan maviye dönerdi; çünkü kâğıt artık kırmızı turnusol gibi davranır.","Kâğıdın rengi kırmızı kalırdı; çünkü turnusol bir kez renk değiştirince bir daha değiştirmez.","Kâğıt sarıya dönerdi; çünkü bazlar turnusolü sarıya çevirir.","Kâğıt beyazlaşırdı; çünkü sabun ayracı yıkayıp götürür."],
[None,"Turnusolün renk değişimi geri dönebilir; bazik ortamda yeniden maviye döner.",
 "Sarı renk zerdeçalın asidik-nötr rengidir; turnusol sarı olmaz.",
 "Ayraç kâğıda emdirilmiştir; kısa bir batırmada yıkanıp gitmez."],
"Sirkeye batırılan mavi turnusol kırmızıya dönmüştür; bu, asidik ortamdaki turnusol rengidir. Kurutulan kâğıt bazik sabunlu suya batırıldığında turnusol yeniden bazik ortamdaki rengine, maviye döner; kâğıt artık kırmızı turnusol gibi davranır. Ayraçlardaki renk değişimi, ortam değişince geri dönebilen bir değişimdir.")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""Single panel: materials neatly laid out on a white kitchen table seen from slightly above: half a purple-red cabbage, a knife and wooden cutting board, a small steel pot, a kitchen strainer, an empty glass jar with lid, six small transparent cups, a dropper, a lemon, a bottle of white vinegar, a bar of soap, a box of baking soda, a jug of water. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Akın, mutfaktaki malzemelerle kırmızı lahanadan ayraç hazırlayıp evdeki bazı sıvıların asidik mi bazik mi olduğunu bulmak istiyor. Kullanabileceği malzemeler çizimde gösterilmiştir.",
[("Akın'ın lahana suyu ayracını hazırlama adımlarını sırasıyla yazınız.","1) Lahanayı doğramak. 2) Doğranan lahanayı tencerede suyla kaynatmak. 3) Soğutup süzgeçten geçirerek mor sıvıyı ayırmak. 4) Sıvıyı kapaklı kavanozda saklamak.",3,
  "Kaynatma ve süzme adımlarını doğru sırayla yazıp doğrama ya da saklama adımlarından birini atlayan cevap 2 puan; yalnız \"lahanayı kaynatırım\" düzeyinde kalan cevap 1 puan."),
 ("Deneyde bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: denenen sıvının türü (limon suyu, sirke, sabunlu su, karbonatlı su, su). Bağımlı: lahana suyunun aldığı renk. Kontrol: eklenen lahana suyu miktarı, sıvı miktarı, bardakların aynı olması.",3,
  "Üç değişken türünden ikisini doğru yazan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
 ("Sudan oluşan bardağın deneydeki görevini açıklayınız.","Su (yaklaşık nötr) lahana suyunun nötr ortamdaki rengini (mor) gösterir; diğer bardaklardaki renkler bu bardakla karşılaştırılarak değişim anlaşılır. Kontrol (karşılaştırma) grubudur.",1,
  "Kısmi puan yoktur.")])
# O2
CIZ["P52"]=tupler([dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="1"),dict(renk="yeşil",ust="yeşil",et="2"),dict(renk="mor",ust="mor",et="3"),dict(renk="yeşil",ust="yeşil",et="4"),dict(renk="pembe-kırmızı",ust="pembe-\nkırmızı",et="5")],gen=(5.4,3.0))
o("deney_yorumlama","orta",
"Bir öğretmen, numaralı tüplerdeki beş sıvıya eşit miktarda kırmızı lahana suyu ekliyor. Tüplerde sirke, kireç suyu, şekerli su, portakal suyu ve sabunlu su vardır; hangisinin hangi tüpte olduğu söylenmemiştir.",
[("Tüplerdeki sıvıları asidik, nötr ve bazik olarak gruplayınız.","Asidik: 1 ve 5. Nötr: 3. Bazik: 2 ve 4.",2,
  "Üç gruptan ikisini doğru veren cevap 1 puan."),
 ("Hangi tüpteki sıvının kesin olarak bilindiğini gerekçesiyle yazınız.","3. tüp şekerli sudur; listede nötr olan tek sıvı şekerli sudur ve mor renk nötr ortamı gösterir.",2,
  "3. tüpü şekerli su olarak bulup gerekçe yazmayan cevap 1 puan."),
 ("2 ve 4 numaralı tüpleri birbirinden ayırt etmek için lahana suyu neden yeterli değildir? Ne önerirsiniz?","İkisi de bazik olduğundan lahana suyu ikisinde de yeşil olmuştur; ayraç aynı grubu ayırt etmez. Kireç suyuna nefes üflenince bulanıklaşması (ya da sabunlu suyun köpürmesi) gibi başka bir özellik gözlenebilir.",3,
  "Lahana suyunun yetersizliğini doğru açıklayıp öneri yazmayan cevap 2 puan; yalnız geçerli bir öneri yazan cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=renk_tablo(["Sıvı","Mavi turnusol","Kırmızı turnusol","Zerdeçal"],[["P","renk:mavi","renk:mavi","renk:kırmızı-kahve"],["R","renk:kırmızı","renk:kırmızı","renk:sarı"],["S","renk:mavi","renk:kırmızı","renk:sarı"]],ilk_gen=1.0,gen_h=1.75)
o("veri_yorumlama","zor",
"Bir laboratuvarda P, R ve S şişelerindeki sıvılar turnusol kâğıtları ve zerdeçallı kâğıtla deneniyor; kâğıtların son renkleri tabloda verilmiştir.",
[("Her sıvının asidik, bazik ya da nötr olduğunu tablodan gerekçe göstererek yazınız.","P bazik: kırmızı turnusol maviye, zerdeçal kırmızı-kahverengiye döndü. R asidik: mavi turnusol kırmızıya döndü. S nötr: iki turnusol de rengini korudu, zerdeçal sarı kaldı.",3,
  "Üç sıvıyı doğru gruplayıp gerekçeyi yalnız biri ya da ikisi için yazan cevap 2 puan; iki sıvıyı doğru gruplayan cevap 1 puan."),
 ("Yalnız zerdeçallı kâğıt kullanılsaydı hangi sıvılar birbirinden ayırt edilemezdi? Neden?","R ve S; zerdeçal asidik ve nötr ortamda aynı renkte (sarı) kalır.",2,
  "R ve S'yi bulup nedeni yazmayan cevap 1 puan."),
 ("Üç sıvıyı tek bir ayraçla ayırt etmek isteyen bir öğrenciye hangi ayracı önerirsiniz? Beklenen renkleri yazınız.","Kırmızı lahana suyu: P'de yeşil, R'de pembe-kırmızı, S'de mor.",2,
  "Lahana suyunu önerip renklerden en az ikisini doğru yazmayan cevap 1 puan.")],"P53")
# O4
GEM["P54"]=("""Two panels side by side showing the same white tablecloth. Panel 1 (left): a large bright yellow stain of turmeric curry sauce on the tablecloth, a spoon beside it. Panel 2 (right): a hand pressing a soapy sponge onto the stain; the area under the foam has turned clearly red-brown, the rest of the stain still yellow. No text, no numbers, no arrows.""",["1","2"])
o("neden_sonuc","orta",
"Annesine yardım eden Bilge, sofra örtüsündeki zerdeçallı yemek lekesini sabunlu süngerle silerken lekenin renginin değiştiğini fark ediyor.",
[("Lekenin renginin değişmesinin nedenini ayraç kavramıyla açıklayınız.","Zerdeçal doğal bir ayraçtır; bazik sabunla karşılaşınca sarıdan kırmızı-kahverengiye döner.",2,
  "Sabunun bazik olduğunu ya da zerdeçalın ayraç olduğunu tek başına yazan cevap 1 puan."),
 ("Bilge, kırmızı-kahverengi bölgeye sirke damlatırsa ne gözler? Nedenini yazınız.","Leke yeniden sarıya döner; sirke asidiktir, bazik ortamı ortadan kaldırır ve zerdeçal asidik ortamda sarı olur.",3,
  "Sarıya döneceğini söyleyip nedeni yazmayan cevap 2 puan; yalnız \"rengi değişir\" diyen cevap 1 puan."),
 ("Bu gözlemi evde zerdeçal ayracıyla yapılabilecek bir deneye dönüştürünüz: hangi sıvıları dener, neye bakarsınız?","Zerdeçal tozuyla boyanmış bez ya da kâğıt parçalarına sirke, limon suyu, su, sabunlu su ve karbonatlı su damlatılır; kırmızı-kahverengiye dönen yerlerdeki sıvılar bazik sayılır.",2,
  "Sıvıları seçip gözlem ölçütünü (kırmızı-kahverengi renk) yazmayan cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=renk_tablo(["Bitki suyu","Sirkede","Saf suda","Sabunlu suda"],[["Mor lahana","renk:pembe-kırmızı","renk:mor","renk:yeşil"],["Pancar","renk:kırmızı","renk:kırmızı","renk:kırmızı"],["Böğürtlen","renk:kırmızı","renk:mor","renk:mavi-yeşil"],["Havuç","renk:turuncu","renk:turuncu","renk:turuncu"]],ilk_gen=1.9,gen_h=1.75)
o("karsilastirma","orta",
"Bir botanik kulübü, dört bitkiden elde ettiği suları sirke, saf su ve sabunlu suyla deniyor ve sonuçları tabloya kaydediyor.",
[("Hangi bitki suları ayraç olarak kullanılabilir? Gerekçesiyle yazınız.","Mor lahana ve böğürtlen; ikisinin rengi de sirkede, saf suda ve sabunlu suda farklıdır.",2,
  "İki bitkiyi bulup gerekçe yazmayan ya da yalnız birini gerekçesiyle veren cevap 1 puan."),
 ("Pancar suyunun rengi çok koyu olduğu hâlde ayraç olarak kullanılamamasının nedenini açıklayınız.","Pancar suyu üç ortamda da kırmızı kalmıştır; rengi ortamın asitlik-bazlık durumuna göre değişmediği için ayraç değildir. Renkli olmak ayraç olmak için yeterli değildir.",3,
  "Rengin değişmediğini belirtip \"renkli olmak yetmez\" sonucunu yazmayan cevap 2 puan; yalnız \"ayraç değildir\" diyen cevap 1 puan."),
 ("Böğürtlen suyu ile mor lahana suyunu karşılaştırınız: ikisi bir sıvıyı aynı gruba mı yerleştirir?","Evet; ikisi de asidik sıvıda kırmızımsı, nötrde mor, bazikte yeşilimsi renk alır. Renk tonları biraz farklı olsa da aynı sıvıyı aynı gruba yerleştirir.",2,
  "\"Evet\" deyip tablodan renk karşılaştırması yapmayan cevap 1 puan.")],"P55")
# O6
GEM["P56"]=("""Single panel: a science classroom poster-like scene. A teacher stands next to a table on which there are three glass bottles with dropper caps: one deep purple liquid (red cabbage extract), one bright yellow liquid (turmeric extract), one dark red-brown liquid (black tea). In front of each bottle lie a few white paper strips. Two students look at them. No text, no numbers, no letters.""",["Lahana suyu","Zerdeçal çözeltisi","Siyah çay"])
o("karar_tasarim","zor",
"Bir okulun fen laboratuvarında turnusol kâğıdı kalmamış. Öğretmen, öğrencilere çizimdeki üç doğal ayraçtan birini seçerek okul kantinindeki içeceklerin asidik mi nötr mü olduğunu belirleme görevi veriyor.",
[("Bu görev için hangi ayracı seçersiniz? Seçmediğiniz iki ayracın neden uygun olmadığını da yazınız.","Lahana suyu seçilmelidir; asidik (pembe-kırmızı) ve nötr (mor) ortamda farklı renk alır. Zerdeçal asidik ve nötr ortamda aynı renkte (sarı) kalır. Siyah çay asidik ortamda açılır ama koyu rengi nötr ortamda karşılaştırmayı zorlaştırır ve bazik ortamda belirgin bir renk vermez.",3,
  "Lahana suyunu doğru gerekçeyle seçip zerdeçalın uygun olmama nedenini yazan ama çayı açıklamayan cevap 2 puan; yalnız lahana suyunu gerekçesiyle seçen cevap 1 puan."),
 ("Seçtiğiniz ayraçla içeceklerin test edilmesinde dikkat edilecek iki güvenlik ya da doğruluk kuralı yazınız.","İçeceklerin tadına bakılmaz (deney kabına alınanlar içilmez); her içeceğe eşit miktarda ayraç eklenir; damlalık her seferinde yıkanır; karşılaştırma için saf sulu bir bardak kullanılır (herhangi ikisi).",2,
  "Yalnız bir kural yazan cevap 1 puan."),
 ("Ayraçların bozulmaması için nasıl saklanması gerektiğini nedeniyle yazınız.","Ağzı kapalı kapta, buzdolabında ya da serin ve karanlık yerde saklanmalıdır; bitkisel kaynaklı oldukları için sıcakta ve ışıkta bozulurlar.",2,
  "Saklama koşulunu yazıp nedenini belirtmeyen cevap 1 puan.")],"P56")
# O7
CIZ["P57"]=kagitlar([dict(once="mavi",sonra="kırmızı",et="Domates\nsuyu"),dict(once="kırmızı",sonra="kırmızı",et="Domates\nsuyu"),dict(once="mavi",sonra="mavi",et="Kabartma\ntozlu su"),dict(once="kırmızı",sonra="mavi",et="Kabartma\ntozlu su")],gen=(5.4,3.1))
o("deney_yorumlama","kolay",
"Mutfakta deney yapan Cem, domates suyunu ve kabartma tozlu suyu mavi ve kırmızı turnusol kâğıtlarıyla deniyor.",
[("Cem'in kâğıtlarına göre domates suyunun ve kabartma tozlu suyun asit-baz grubunu yazınız.","Domates suyu asidik, kabartma tozlu su baziktir.",2,
  "Yalnız birini doğru yazan cevap 1 puan."),
 ("Her sıvı için hangi kâğıttaki değişimin sonuca götürdüğünü açıklayınız.","Domates suyunda mavi turnusolün kırmızıya dönmesi asitliği; kabartma tozlu suda kırmızı turnusolün maviye dönmesi bazlığı gösterir. Diğer kâğıtların rengini koruması bu sonucu destekler.",2,
  "Kâğıtlardan yalnız biri için doğru açıklama yapan cevap 1 puan."),
 ("Turnusol boyasının kaynağını yazınız ve bunun turnusolü \"doğal ayraç\" yapıp yapmadığını tartışınız.","Turnusol boyası likenlerden elde edilir; kaynağı doğal olduğu için turnusol de doğal kökenli bir ayraçtır, ancak laboratuvarda kâğıda emdirilerek hazırlanır.",2,
  "Kaynağı (liken) doğru yazıp tartışma yapmayan cevap 1 puan.")],"P57")
# O8
CIZ["P58"]=cubuklar(["Pembe-\nkırmızı","Mor","Yeşil","Kararsız"],[12,4,10,4],"Öğrenci sayısı",renk=["pembe-kırmızı","mor","yeşil","gri"],ylim=(0,14),gen=(4.6,2.8),xl="Tahmin edilen renk")
o("veri_yorumlama","orta",
"Öğretmen, sabunlu suya lahana suyu eklemeden önce 30 öğrenciden oluşacak rengi tahmin etmelerini istiyor; sonuçlar grafikte gösterilmiştir.",
[("Doğru tahmin yapan öğrenci sayısını gerekçesiyle yazınız.","10 öğrenci; sabunlu su baziktir ve lahana suyu bazik ortamda yeşil olur.",2,
  "10 sayısını gerekçesiz veren cevap 1 puan."),
 ("Pembe-kırmızı tahmini yapan öğrencilerin olası kavram yanılgısını yazınız.","Sabunu asidik sanmışlardır ya da lahana suyunun asidik ve bazik ortamdaki renklerini karıştırmışlardır.",2,
  "Yanılgıyı belirsiz biçimde (\"yanlış bilmişler\") ifade eden cevap 1 puan."),
 ("Mor tahmini yapan öğrencilere tahminlerini sınamaları için bir deney öneriniz.","Eşit miktarda saf suya ve sabunlu suya aynı miktarda lahana suyu ekleyip renkleri karşılaştırmak; sabunlu sudaki renk saf sudaki mordan farklıysa tahmin çürütülür.",2,
  "Deney önerip karşılaştırma tüpünü (saf su) belirtmeyen cevap 1 puan.")],"P58")
# O9
GEM["P59"]=("""Single panel: a garden with two flowering hydrangea bushes of the same variety planted side by side, separated by a small stone path. The left bush has clearly blue flowers, the right bush has clearly pink flowers. In the foreground a gardener kneels holding a small trowel and a bag of white garden lime. No text, no numbers, no arrows.""",["Sol bahçe","Sağ bahçe"])
o("model_benzetme","zor",
"Bir bahçıvan, aynı tür ortancaların sol bahçede mavi, sağ bahçede pembe açtığını gösteriyor. Bu tür ortanca asidik toprakta mavi, bazik toprakta pembe çiçek açar.",
[("İki bahçenin toprağı asitlik-bazlık bakımından nasıldır? Açıklayınız.","Sol bahçenin toprağı asidik (mavi çiçek), sağ bahçenin toprağı baziktir (pembe çiçek).",2,
  "Bahçelerden yalnız birini doğru açıklayan cevap 1 puan."),
 ("Ortancanın bir ayraca benzetilmesinin uygun ve uygun olmayan yönlerini birer tane yazınız.","Uygun yönü: ortamın (toprağın) asitlik-bazlık durumuna göre farklı renk alması. Uygun olmayan yönü: renk değişimi hemen değil bitki büyürken ortaya çıkar; ortanca bir sıvıya eklenip kullanılamaz.",3,
  "Uygun yönü doğru yazıp uygun olmayan yönü yazmayan cevap 2 puan; yalnız \"renk değiştirir\" diyen cevap 1 puan."),
 ("Bahçıvan elindeki kireci sol bahçeye serperse ortancaların çiçek rengi sonraki yıllarda nasıl değişebilir? Nedenini yazınız.","Pembeye doğru değişebilir; kireç bazik olduğu için toprağın asitliğini azaltır.",2,
  "Değişimi doğru yönde verip nedenini yazmayan cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=sema(["Sıvıya\nzerdeçal\nkâğıdı batır","Kırmızı-\nkahve oldu\nmu?","Sıvıya mavi\nturnusol\nbatır","Kırmızı\noldu mu?"],gen=(6,1.45),w=1.75,h=1.0,renk="#fff8e1",kenar="#ff8f00")
o("surec_siralama","zor",
"Bir öğrenci, bilinmeyen sıvıları iki ayraçla sınıflandırmak için akış şeması hazırlıyor. Şemadaki soruların \"Evet\" ve \"Hayır\" dalları henüz çizilmemiştir.",
[("2. kutudaki soruya \"Evet\" cevabı veren sıvı için hangi sonuç yazılmalıdır? Neden?","Sıvı baziktir; zerdeçal yalnız bazik ortamda kırmızı-kahverengiye döner. Bu sıvı için 3. adıma geçmeye gerek yoktur.",2,
  "\"Bazik\" sonucunu gerekçesiz veren cevap 1 puan."),
 ("2. kutuya \"Hayır\", 4. kutuya \"Evet\" ve \"Hayır\" cevapları veren sıvılar için sonuçları yazınız.","2: Hayır, 4: Evet → asidik. 2: Hayır, 4: Hayır → nötr.",3,
  "İki sonucu doğru verip gerekçe yazmayan cevap 2 puan; yalnız birini doğru veren cevap 1 puan."),
 ("Bu şemayı yalnız kırmızı lahana suyu kullanarak kısaltınız. Kaç soru yeterli olur?","Lahana suyu eklenir; renk pembe-kırmızıysa asidik, morsa nötr, yeşilse baziktir. Tek bir renk gözlemi (ya da en fazla iki soru) yeterlidir.",2,
  "Lahana suyunun üç rengini doğru yazıp soru sayısını belirtmeyen cevap 1 puan.")],"P60")
# O11
GEM["P61"]=("""Three panels side by side, all showing the same glass jar containing deep purple red-cabbage extract with a closed lid. Panel 1: the jar on a sunny kitchen windowsill, with sunlight falling on it. Panel 2: the same jar inside a refrigerator on a shelf. Panel 3: the same jar without its lid on a warm radiator, with a few fruit flies around it. No text, no numbers, no arrows.""",["1","2","3"])
o("deney_tasarimi","zor",
"Duygu, lahana suyu ayracının hangi koşulda en uzun süre bozulmadan kalacağını araştırmak istiyor. Çizimde düşündüğü üç saklama koşulu gösterilmiştir.",
[("Duygu'nun araştırma sorusunu ve bir hipotez yazınız.","Soru: Lahana suyu hangi saklama koşulunda en uzun süre bozulmadan kalır? Hipotez: Buzdolabında, ağzı kapalı kapta saklanan lahana suyu en uzun süre bozulmadan kalır.",2,
  "Yalnız araştırma sorusunu ya da yalnız hipotezi doğru yazan cevap 1 puan."),
 ("Çizimdeki üç koşulun karşılaştırılmasında bir sorun vardır. Sorunu bulunuz ve deneyi düzeltiniz.","3. kavanozun kapağı açıktır; hem sıcaklık hem kapak durumu değişmiştir. Bir seferde tek değişken değiştirilmeli: ya kapaklar hep kapalı olup yalnız yer (ışık-sıcaklık) değiştirilmeli ya da sıcaklık aynı tutulup kapak durumu karşılaştırılmalıdır.",3,
  "Kapak farkını bulup düzeltme önermeyen cevap 2 puan; yalnız \"değişkenler karışmış\" diyen cevap 1 puan."),
 ("Bozulmayı nasıl ölçeceğinizi yazınız.","Belli aralıklarla (ör. her iki günde bir) her kavanozdan eşit miktarda lahana suyu alıp sirkeye ve sabunlu suya eklemek; renklerin taze lahana suyunun verdiği renklere ne kadar benzediğini karşılaştırmak; ayrıca koku ve bulanıklığı kaydetmek.",2,
  "Bir ölçüt önerip karşılaştırma yöntemini yazmayan cevap 1 puan.")],"P61")
# O12
CIZ["P62"]=agac(["Kırmızı lahana suyu asidik ortamda pembe-kırmızı olur.","Zerdeçal nötr ortamda kırmızı-kahverengi olur.","Kırmızı turnusol bazik ortamda maviye döner."])
o("tanilayici_agac","orta",
"Ayraçlar konusundaki bir etkinlikte öğrenciler, panodaki tanılayıcı dallanmış ağaçta ifadeleri I'den başlayarak doğru (D) ya da yanlış (Y) diye değerlendiriyor.",
[("Bütün ifadeleri doğru değerlendiren bir öğrencinin ulaşacağı çıkışı yolu göstererek yazınız.","I: D, II: Y, III: D → 3. çıkış.",2,
  "D-Y değerlendirmesini doğru yapıp çıkışı yanlış okuyan cevap 1 puan."),
 ("6. çıkışa ulaşan bir öğrencinin hangi ifadeleri yanlış değerlendirdiğini yazınız.","6. çıkış Y, D, Y yoludur; öğrenci I'i Y, II'yi D, III'ü Y saymıştır; üç ifadeyi de yanlış değerlendirmiştir.",2,
  "6. çıkışın yolunu doğru yazıp yanlış değerlendirilen ifadeleri belirtmeyen cevap 1 puan."),
 ("II numaralı ifadeyi doğru hâle getiriniz.","Zerdeçal nötr ortamda sarı renktedir (ya da: Zerdeçal bazik ortamda kırmızı-kahverengi olur).",1,
  "Kısmi puan yoktur.")],"P62")
# O13
CIZ["P63"]=cizgiler([0,1,2,3,4,5],[[0,0,0,1,2,2]],[""],"Eklenen sabunlu su (damla)","Renk kodu",ylim=(-.3,2.5),gen=(5,2.9))
o("grafik_yorumlama","zor",
"Bir öğrenci, pembe-kırmızı renkli limonlu lahana suyuna damla damla sabunlu su ekliyor ve rengi kodluyor: pembe-kırmızı = 0, mor = 1, yeşil = 2. Sonuçlar grafikte verilmiştir (temsilî veriler).",
[("Kaçıncı damladan sonra karışım nötr olmuştur? Grafikten gösteriniz.","3. damladan sonra; renk kodu 1 (mor) olmuştur.",1,
  "Kısmi puan yoktur."),
 ("İlk iki damlada renk neden değişmemiştir? Açıklayınız.","Karışımdaki limon asidi fazladır; ilk damlalardaki az miktarda baz asidin etkisini gidermeye yetmemiş, ortam asidik kalmıştır.",3,
  "Asidin fazla olduğunu belirtip bazın yetersizliğini açıklamayan cevap 2 puan; yalnız \"hâlâ asidik\" diyen cevap 1 puan."),
 ("Deney limon yerine sirkeyle tekrarlanırsa grafiğin biçimi hakkında ne söylenebilir? Neyin aynı tutulması gerekir?","Biçim benzer olur (önce pembe-kırmızı, sonra mor, sonra yeşil) ama renk değişimleri farklı damla sayılarında görülebilir; karşılaştırma için asit ve lahana suyu miktarları ile damla büyüklüğü aynı tutulmalıdır.",3,
  "Benzer biçimi ve değişebilecek damla sayısını yazıp aynı tutulacakları belirtmeyen cevap 2 puan; yalnız biçimin benzer olacağını yazan cevap 1 puan.")],"P63")
# O14
GEM["P64"]=("""Single panel: a classroom with a whiteboard (blank, no writing). Three students stand at the front, each holding one object: the first holds a glass of purple red-cabbage juice, the second holds a strip of yellow turmeric paper, the third holds a blue test paper strip. Each student has an empty speech bubble above the head (no text inside). The teacher sits at the side listening. No text, no numbers, no letters.""",["Gül","Hasan","İrem"])
o("gorus_degerlendirme","orta",
"Sınıfta üç öğrenci ellerindeki ayraçlarla ilgili görüşlerini söylüyor.\nGül: \"Lahana suyuyla bir sıvının asidik, nötr ya da bazik olduğunu tek başına bulabilirim.\"\nHasan: \"Zerdeçallı kâğıdım sarı kaldıysa sıvı kesinlikle asidiktir.\"\nİrem: \"Mavi turnusol kâğıdım rengini koruduysa sıvı bazik ya da nötrdür.\"",
[("Hangi öğrencilerin görüşleri doğrudur? Gerekçelerini yazınız.","Gül doğru: lahana suyu üç ortamda üç farklı renk alır. İrem doğru: mavi turnusol yalnız asidik ortamda kırmızıya döner; bazik ve nötr ortamda mavi kalır.",3,
  "İki öğrenciyi bulup yalnız biri için gerekçe yazan cevap 2 puan; yalnız bir öğrenciyi gerekçesiyle veren cevap 1 puan."),
 ("Yanlış görüşü düzeltiniz.","Hasan yanılıyor: zerdeçal asidik ve nötr ortamda sarı kalır; sarı kalması sıvının asidik ya da nötr olduğunu gösterir, kesin asidik olduğunu göstermez.",2,
  "Hasan'ı bulup düzeltmeyi yapmayan cevap 1 puan."),
 ("Hasan'ın sıvısının asidik mi nötr mü olduğunu anlaması için ne yapması gerekir?","Sıvıyı mavi turnusolle ya da lahana suyuyla da denemelidir; mavi turnusol kırmızıya dönerse ya da lahana suyu pembe-kırmızı olursa sıvı asidiktir.",2,
  "İkinci bir ayraç önerip beklenen sonucu yazmayan cevap 1 puan.")],"P64")
# O15
o("hipotez_sinama","zor",
"Serkan, siyah çayın asidik ortamda renginin açıldığını biliyor ve \"Siyah çay bazik ortamda da renk değiştirir.\" hipotezini sınamak istiyor. Elinde demlenmiş çay, karbonat, sabun, saf su ve özdeş bardaklar var.",
[("Hipotezi sınamak için bir deney planı yazınız (gruplar ve sabit tutulanlar).","Üç bardağa eşit miktarda çay konur. Birinci bardağa saf su (kontrol), ikinciye karbonatlı su, üçüncüye sabunlu su aynı miktarda eklenir. Çay miktarı, sıcaklık, eklenen sıvı miktarı ve bekleme süresi aynı tutulur.",3,
  "Kontrol bardağını ve en az bir bazik sıvıyı içeren planı yazıp sabit tutulanları belirtmeyen cevap 2 puan; yalnız \"çaya karbonat eklerim\" diyen cevap 1 puan."),
 ("Hipotezi destekleyen ve çürüten birer olası sonuç yazınız.","Destekleyen: bazik sıvı eklenen bardaklardaki çayın rengi kontrol bardağınınkinden belirgin biçimde farklı (ör. daha koyu kırmızı-kahverengi) olur. Çürüten: bazik sıvı eklenen bardakların rengi kontrol bardağıyla aynı kalır.",2,
  "Sonuçlardan yalnız birini yazan cevap 1 puan."),
 ("Kontrol bardağına neden saf su eklendiğini açıklayınız.","Bazik sıvı eklemenin yanında yalnızca sulanmanın da rengi açabileceğini hesaba katmak için; renk farkının sulanmadan değil bazlıktan kaynaklandığını gösterir.",2,
  "Kontrol grubu olduğunu söyleyip sulanma etkisini açıklamayan cevap 1 puan.")])

_harf_duzelt()
